
import random
from strategy import generate_strategy
from evaluator import evaluate_clustering
from optimizer import optimize_strategy

class ClusteringAgent:
    def __init__(self, max_iters=10):
        self.max_iters = max_iters

    def run(self, X):
        strategy = generate_strategy()
        best_result = {"score": -1}

        for i in range(self.max_iters):
            print(f"\n[Iteration {i+1}] Strategy:", strategy)

            labels = strategy["model"].fit_predict(X)
            score = evaluate_clustering(X, labels)

            print("Score:", score)

            if score > best_result.get("score", -1):
                best_result = {
                    "algorithm": strategy["name"],
                    "params": strategy["params"],
                    "score": score
                }

            strategy = optimize_strategy(strategy, score)

        return best_result
