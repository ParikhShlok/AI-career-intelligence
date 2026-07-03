import os
import json
import random
import pandas as pd
import numpy as np

# Job roles list
roles = [
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "ML Engineer",
    "Data Analyst",
    "DevOps Engineer"
]


class NPMultiOutputNN:
    """A pure NumPy-based Multi-Output Feedforward Neural Network.

    Features: 7 inputs
    Shared layers:
        - Layer 1: Dense (64) + ReLU
        - Layer 2: Dense (32) + ReLU
    Heads:
        - Employability: Dense (1) + Sigmoid
        - Role Recommendation: Dense (6) + Softmax
        - Salary: Dense (1) + Linear
    """

    def __init__(self, input_dim=7, hidden1=64, hidden2=32, num_roles=6):
        # He initialization for weight matrices
        self.W1 = np.random.randn(input_dim, hidden1).astype(np.float32) * np.sqrt(2.0 / input_dim)
        self.b1 = np.zeros((1, hidden1), dtype=np.float32)

        self.W2 = np.random.randn(hidden1, hidden2).astype(np.float32) * np.sqrt(2.0 / hidden1)
        self.b2 = np.zeros((1, hidden2), dtype=np.float32)

        # Heads initialization
        self.W_emp = np.random.randn(hidden2, 1).astype(np.float32) * np.sqrt(2.0 / hidden2)
        self.b_emp = np.zeros((1, 1), dtype=np.float32)

        self.W_role = np.random.randn(hidden2, num_roles).astype(np.float32) * np.sqrt(2.0 / hidden2)
        self.b_role = np.zeros((1, num_roles), dtype=np.float32)

        self.W_sal = np.random.randn(hidden2, 1).astype(np.float32) * np.sqrt(2.0 / hidden2)
        self.b_sal = np.zeros((1, 1), dtype=np.float32)

        # Optimization states (Adam optimizer)
        self.params = [
            "W1", "b1", "W2", "b2",
            "W_emp", "b_emp", "W_role", "b_role", "W_sal", "b_sal"
        ]
        self.m = {p: np.zeros_like(getattr(self, p)) for p in self.params}
        self.v = {p: np.zeros_like(getattr(self, p)) for p in self.params}
        self.t = 0

    def forward(self, X):
        # Layer 1
        self.z1 = np.dot(X, self.W1) + self.b1
        self.a1 = np.maximum(0, self.z1)  # ReLU

        # Layer 2
        self.z2 = np.dot(self.a1, self.W2) + self.b2
        self.a2 = np.maximum(0, self.z2)  # ReLU

        # Head 1: Employability (Sigmoid)
        self.z_emp = np.dot(self.a2, self.W_emp) + self.b_emp
        self.a_emp = 1.0 / (1.0 + np.exp(-np.clip(self.z_emp, -50, 50)))

        # Head 2: Role (Softmax)
        self.z_role = np.dot(self.a2, self.W_role) + self.b_role
        shift_z = self.z_role - np.max(self.z_role, axis=1, keepdims=True)
        exps = np.exp(shift_z)
        self.a_role = exps / np.sum(exps, axis=1, keepdims=True)

        # Head 3: Salary (Linear)
        self.z_sal = np.dot(self.a2, self.W_sal) + self.b_sal
        self.a_sal = self.z_sal

        return self.a_emp, self.a_role, self.a_sal

    def backward(self, X, y_emp, y_role, y_sal, reg=1e-4):
        B = X.shape[0]

        # Output gradients
        dz_emp = (self.a_emp - y_emp.reshape(-1, 1)) / B

        num_roles = self.W_role.shape[1]
        y_role_one_hot = np.zeros((B, num_roles), dtype=np.float32)
        y_role_one_hot[np.arange(B), y_role] = 1.0
        dz_role = (self.a_role - y_role_one_hot) / B

        dz_sal = (self.a_sal - y_sal.reshape(-1, 1)) / B

        # Gradients of head parameters
        dW_emp = np.dot(self.a2.T, dz_emp) + reg * self.W_emp
        db_emp = np.sum(dz_emp, axis=0, keepdims=True)

        dW_role = np.dot(self.a2.T, dz_role) + reg * self.W_role
        db_role = np.sum(dz_role, axis=0, keepdims=True)

        dW_sal = np.dot(self.a2.T, dz_sal) + reg * self.W_sal
        db_sal = np.sum(dz_sal, axis=0, keepdims=True)

        # Backpropagation to Layer 2
        da2 = np.dot(dz_emp, self.W_emp.T) + np.dot(dz_role, self.W_role.T) + np.dot(dz_sal, self.W_sal.T)
        dz2 = da2 * (self.z2 > 0)

        dW2 = np.dot(self.a1.T, dz2) + reg * self.W2
        db2 = np.sum(dz2, axis=0, keepdims=True)

        # Backpropagation to Layer 1
        da1 = np.dot(dz2, self.W2.T)
        dz1 = da1 * (self.z1 > 0)

        dW1 = np.dot(X.T, dz1) + reg * self.W1
        db1 = np.sum(dz1, axis=0, keepdims=True)

        return {
            "W1": dW1, "b1": db1, "W2": dW2, "b2": db2,
            "W_emp": dW_emp, "b_emp": db_emp,
            "W_role": dW_role, "b_role": db_role,
            "W_sal": dW_sal, "b_sal": db_sal
        }

    def update_params(self, grads, lr=0.005, beta1=0.9, beta2=0.999, eps=1e-8):
        self.t += 1
        for p in self.params:
            g = grads[p]
            self.m[p] = beta1 * self.m[p] + (1.0 - beta1) * g
            self.v[p] = beta2 * self.v[p] + (1.0 - beta2) * (g ** 2)

            m_hat = self.m[p] / (1.0 - beta1 ** self.t)
            v_hat = self.v[p] / (1.0 - beta2 ** self.t)

            val = getattr(self, p)
            val -= lr * m_hat / (np.sqrt(v_hat) + eps)
            setattr(self, p, val)

    def save_weights(self, path):
        weights = {p: getattr(self, p).tolist() for p in self.params}
        with open(path, "w") as f:
            json.dump(weights, f, indent=4)
            print(f"Saved weights to {path}")

    def load_weights(self, path):
        with open(path, "r") as f:
            weights = json.load(f)
        for p in self.params:
            setattr(self, p, np.array(weights[p], dtype=np.float32))


def train_and_save_model():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(current_dir, "career_dataset.csv")
    prediction_app_dir = os.path.dirname(current_dir)
    resources_dir = os.path.join(prediction_app_dir, "resources")
    os.makedirs(resources_dir, exist_ok=True)

    # 1. Generate or load dataset
    if not os.path.exists(dataset_path):
        print("Generating career dataset...")
        data = []
        for _ in range(3000):
            cgpa = round(random.uniform(5.5, 10.0), 2)
            skills = random.randint(2, 15)
            projects = random.randint(0, 8)
            internship = random.randint(0, 1)
            certifications = random.randint(0, 8)
            dsa = random.randint(1, 10)
            communication = random.randint(1, 10)

            score = (
                cgpa * 8
                + skills * 5
                + projects * 6
                + internship * 15
                + certifications * 3
                + dsa * 4
                + communication * 4
            )
            employability = 1 if score > 120 else 0

            if skills >= 12:
                role = "Full Stack Developer"
            elif skills >= 10 and projects >= 4:
                role = "Backend Developer"
            elif skills >= 9 and dsa >= 8:
                role = "ML Engineer"
            elif communication >= 8:
                role = "Data Analyst"
            else:
                role = random.choice(roles)

            salary = round(
                3.0
                + cgpa * 0.5
                + skills * 0.4
                + projects * 0.6
                + internship * 1.5
                + certifications * 0.3,
                2,
            )

            data.append([cgpa, skills, projects, internship, certifications, dsa, communication, employability, role, salary])

        df = pd.DataFrame(
            data,
            columns=["cgpa", "skills", "projects", "internship", "certifications", "dsa", "communication", "employability", "role", "salary"]
        )
        df.to_csv(dataset_path, index=False)
        print(f"Generated dataset of {len(df)} rows.")
    else:
        print(f"Loading existing dataset from {dataset_path}")
        df = pd.read_csv(dataset_path)

    # 2. Features and Targets
    feature_cols = ["cgpa", "skills", "projects", "internship", "certifications", "dsa", "communication"]
    X = df[feature_cols].values.astype(np.float32)

    # Scale inputs
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std[std == 0.0] = 1.0
    X_scaled = (X - mean) / std

    # Role indexing
    roles_list = sorted(list(set(df["role"].unique())))
    role_to_index = {r: i for i, r in enumerate(roles_list)}

    y_emp = df["employability"].values.astype(np.float32)
    y_role = df["role"].map(role_to_index).values.astype(np.int32)
    y_sal = df["salary"].values.astype(np.float32)

    # Train/Validation Split (85% train, 15% val)
    indices = np.arange(len(df))
    np.random.shuffle(indices)
    split = int(0.85 * len(df))
    train_idx, val_idx = indices[:split], indices[split:]

    X_train, X_val = X_scaled[train_idx], X_scaled[val_idx]
    y_emp_train, y_emp_val = y_emp[train_idx], y_emp[val_idx]
    y_role_train, y_role_val = y_role[train_idx], y_role[val_idx]
    y_sal_train, y_sal_val = y_sal[train_idx], y_sal[val_idx]

    # Initialize neural network
    nn = NPMultiOutputNN(input_dim=7, hidden1=64, hidden2=32, num_roles=len(roles_list))

    # 3. Training Loop
    epochs = 40
    batch_size = 64
    num_batches = len(X_train) // batch_size

    print("Training NumPy Multi-Output Neural Network...")
    for epoch in range(1, epochs + 1):
        # Shuffle training set
        shuffle_idx = np.arange(len(X_train))
        np.random.shuffle(shuffle_idx)
        X_train = X_train[shuffle_idx]
        y_emp_train = y_emp_train[shuffle_idx]
        y_role_train = y_role_train[shuffle_idx]
        y_sal_train = y_sal_train[shuffle_idx]

        epoch_loss = 0.0
        for b in range(num_batches):
            start = b * batch_size
            end = start + batch_size
            X_batch = X_train[start:end]
            y_emp_batch = y_emp_train[start:end]
            y_role_batch = y_role_train[start:end]
            y_sal_batch = y_sal_train[start:end]

            # Forward
            nn.forward(X_batch)
            # Backward
            grads = nn.backward(X_batch, y_emp_batch, y_role_batch, y_sal_batch)
            # Optimize weights
            nn.update_params(grads, lr=0.005)

        # Validation evaluation
        val_emp_preds, val_role_preds, val_sal_preds = nn.forward(X_val)

        # Accuracy calculations
        val_emp_acc = np.mean((val_emp_preds >= 0.5).astype(np.float32) == y_emp_val.reshape(-1, 1))
        val_role_acc = np.mean(np.argmax(val_role_preds, axis=1) == y_role_val)
        val_sal_mae = np.mean(np.abs(val_sal_preds.flatten() - y_sal_val))

        if epoch % 5 == 0 or epoch == 1:
            print(
                f"Epoch {epoch:02d} | Val Emp Acc: {val_emp_acc:.4f} | "
                f"Val Role Acc: {val_role_acc:.4f} | Val Salary MAE: {val_sal_mae:.4f}"
            )

    # 4. Save model weights and metadata
    weights_path = os.path.join(resources_dir, "career_model_weights.json")
    nn.save_weights(weights_path)

    metadata = {
        "feature_columns": feature_cols,
        "mean": mean.tolist(),
        "std": std.tolist(),
        "roles": roles_list
    }
    metadata_path = os.path.join(resources_dir, "metadata.json")
    with open(metadata_path, "w") as f:
        json.dump(metadata, f, indent=4)
    print(f"Saved scaling and label metadata to {metadata_path}")


if __name__ == "__main__":
    train_and_save_model()
