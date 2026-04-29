
import numpy as np
from sklearn import datasets
from agent import ClusteringAgent

def load_data():
    # Example dataset (you can replace with your own)
    X, _ = datasets.make_blobs(n_samples=1000, centers=4, random_state=42)
    return X

if __name__ == "__main__":
    X = load_data()
    agent = ClusteringAgent(max_iters=10)
    best_result = agent.run(X)

    print("\n=== Final Best Result ===")
    print("Algorithm:", best_result['algorithm'])
    print("Params:", best_result['params'])
    print("Score:", best_result['score'])
