"""Stage 5: train LightGBM theft classifier and Isolation Forest; split by customer; report PR-AUC and precision@top5%."""

from losslens import config


def split_by_customer(features, labels):
    raise NotImplementedError


def train_lightgbm(X_train, y_train):
    raise NotImplementedError


def train_isolation_forest(X):
    raise NotImplementedError


def evaluate(model, X_test, y_test, top_k=config.TOP_K_PCT):
    raise NotImplementedError


def run():
    raise NotImplementedError
