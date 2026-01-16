from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression

from config import TrainConfig

def build_pipeline(cfg: TrainConfig) -> Pipeline:
    tfidf = TfidfVectorizer(
        max_features=cfg.max_features,
        ngram_range=cfg.ngram_range,
        min_df=cfg.min_df,
        lowercase=True,
        strip_accents="unicode",
    )

    lr = LogisticRegression(
        C=cfg.C,
        max_iter=cfg.max_iter,
        class_weight="balanced",
        solver="liblinear",
    )

    clf = OneVsRestClassifier(lr)

    return Pipeline(
        steps=[
            ("tfidf", tfidf),
            ("clf", clf),
        ]
    )
