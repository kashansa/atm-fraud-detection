from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

def train_models(data):
    X = data.drop("fraud", axis=1)
    y = data["fraud"]

    # Missing values fill karne ke liye imputer
    imputer = SimpleImputer(strategy="mean")
    X_imputed = imputer.fit_transform(X)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_imputed)

    nb = GaussianNB()
    lr = LogisticRegression(max_iter=1000)
    svm = SVC(kernel='rbf', probability=True)

    nb.fit(X_scaled, y)
    lr.fit(X_scaled, y)
    svm.fit(X_scaled, y)

    return nb, lr, svm, scaler
