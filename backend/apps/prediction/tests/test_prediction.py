import pytest
import numpy as np
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from apps.prediction.services.train_model import NPMultiOutputNN

User = get_user_model()


def test_neural_network_dimensions_and_forward_pass():
    """Verify that the NumPy neural network layers return correct shapes and values."""
    nn = NPMultiOutputNN(input_dim=7, hidden1=16, hidden2=8, num_roles=6)

    # 5 samples, 7 features
    X = np.random.randn(5, 7).astype(np.float32)

    emp, role, sal = nn.forward(X)

    assert emp.shape == (5, 1)
    assert role.shape == (5, 6)
    assert sal.shape == (5, 1)

    # Sigmoid activation output bounds [0, 1]
    assert np.all(emp >= 0.0) and np.all(emp <= 1.0)

    # Softmax activation rows sum to 1
    assert np.allclose(np.sum(role, axis=1), 1.0)


@pytest.mark.django_db
def test_prediction_api_unauthenticated():
    """Verify that the prediction API rejects unauthenticated requests."""
    client = APIClient()
    response = client.get("/api/v1/predict/")
    assert response.status_code == 401

    response = client.post("/api/v1/predict/", data={})
    assert response.status_code == 401
