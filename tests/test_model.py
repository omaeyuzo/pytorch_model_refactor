import pytest
import torch

from pytorch_model_refactor.model import NeuralNetwork


@pytest.mark.parametrize("batch_size", [1, 2, 10])
def test_model_output_shape(batch_size: int) -> None:
    model = NeuralNetwork()
    x = torch.rand(batch_size, 28, 28)

    output = model(x)

    assert output.shape == (batch_size, 10)


def test_model_output_is_finite() -> None:
    model = NeuralNetwork()
    x = torch.rand(2, 28, 28)

    output = model(x)

    assert torch.isfinite(output).all()
