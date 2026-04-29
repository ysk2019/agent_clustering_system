
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score

def evaluate_clustering(X, labels):
    # NOTE: unsupervised case: using pseudo ground truth via clustering consistency
    # Here we simulate by splitting dataset
    half = len(labels)//2
    l1 = labels[:half]
    l2 = labels[half:half+len(l1)]

    nmi = normalized_mutual_info_score(l1, l2)
    ari = adjusted_rand_score(l1, l2)

    return 0.5 * (nmi + ari)
