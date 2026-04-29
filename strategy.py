
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
import random

def generate_strategy():
    algo = random.choice(["kmeans", "dbscan", "agglo"])

    if algo == "kmeans":
        k = random.randint(2, 10)
        return {
            "name": "KMeans",
            "params": {"n_clusters": k},
            "model": KMeans(n_clusters=k, n_init=10)
        }

    elif algo == "dbscan":
        eps = random.uniform(0.1, 1.0)
        return {
            "name": "DBSCAN",
            "params": {"eps": eps},
            "model": DBSCAN(eps=eps)
        }

    else:
        k = random.randint(2, 10)
        return {
            "name": "Agglomerative",
            "params": {"n_clusters": k},
            "model": AgglomerativeClustering(n_clusters=k)
        }
