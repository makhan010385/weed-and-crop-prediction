"""Pure-NumPy inference fallback for the project's .keras CNN models.

Used automatically by app.py when TensorFlow cannot be imported (for
example on machines where the TensorFlow DLL is blocked by an application
control policy). Model weights are read with h5py from the
model.weights.h5 member inside the .keras zip archive, and the forward
pass is computed with NumPy only.

Only the layer types used by these models are implemented:
Rescaling (1/255), Conv2D 3x3 valid + ReLU, MaxPooling2D 2x2,
Flatten, Dense + ReLU, Dense + softmax/sigmoid output.
"""

import tempfile
import zipfile
from pathlib import Path

import h5py
import numpy as np

CONV_LAYERS = ["conv2d", "conv2d_1", "conv2d_2"]
DENSE_LAYERS = ["dense", "dense_1"]


def _relu(x):
    return np.maximum(x, 0)


def _conv2d_valid(x, w, b):
    """x: (H, W, Cin); w: (kh, kw, Cin, Cout); b: (Cout,)"""
    kh, kw = w.shape[0], w.shape[1]
    patches = np.lib.stride_tricks.sliding_window_view(x, (kh, kw), axis=(0, 1))
    # patches: (OH, OW, Cin, kh, kw) -> (OH, OW, kh, kw, Cin)
    patches = patches.transpose(0, 1, 3, 4, 2)
    out = np.tensordot(patches, w, axes=([2, 3, 4], [0, 1, 2]))
    return out + b


def _maxpool2(x):
    h2, w2 = x.shape[0] // 2, x.shape[1] // 2
    x = x[: h2 * 2, : w2 * 2].reshape(h2, 2, w2, 2, x.shape[2])
    return x.max(axis=(1, 3))


def _softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


class NumpyCNN:
    """Drop-in replacement for a loaded keras model for these CNNs."""

    def __init__(self, keras_path):
        keras_path = Path(keras_path)
        with zipfile.ZipFile(keras_path) as z:
            h5_bytes = z.read("model.weights.h5")
        with tempfile.NamedTemporaryFile(suffix=".h5", delete=False) as tmp:
            tmp.write(h5_bytes)
            tmp_path = tmp.name
        try:
            with h5py.File(tmp_path, "r") as f:
                layers = f["layers"]
                self.conv = [
                    (layers[name]["vars"]["0"][()], layers[name]["vars"]["1"][()])
                    for name in CONV_LAYERS
                ]
                self.dense = [
                    (layers[name]["vars"]["0"][()], layers[name]["vars"]["1"][()])
                    for name in DENSE_LAYERS
                ]
        finally:
            Path(tmp_path).unlink(missing_ok=True)

        self.binary = self.dense[-1][0].shape[1] == 1

    def predict(self, batch, verbose=0):
        """batch: (N, H, W, 3) float array in 0-255 range."""
        results = [self._forward(img) for img in batch]
        return np.stack(results)

    def _forward(self, img):
        x = img.astype(np.float32) / 255.0
        for w, b in self.conv:
            x = _maxpool2(_relu(_conv2d_valid(x, w, b)))
        x = x.reshape(-1)
        w, b = self.dense[0]
        x = _relu(x @ w + b)
        w, b = self.dense[1]
        z = x @ w + b
        if self.binary:
            return np.array([1.0 / (1.0 + np.exp(-z[0]))], dtype=np.float32)
        return _softmax(z).astype(np.float32)
