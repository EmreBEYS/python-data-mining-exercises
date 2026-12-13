"""Bölüm 13 için açıkça sentetik iki uçtan uca eğitim uygulaması."""
import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.compose import TransformedTargetRegressor
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression,LogisticRegression
from sklearn.metrics import accuracy_score,f1_score,roc_auc_score
from sklearn.model_selection import (StratifiedKFold,TimeSeriesSplit,
                                     cross_val_score,train_test_split)
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from exercises.regression import regression_metrics


def synthetic_diabetes(seed=42):
    """240 kurgusal kayıt; Pima verisi veya klinik gerçek değildir."""
    rng=np.random.default_rng(seed); size=240
    frame=pd.DataFrame({
        'Pregnancies':rng.integers(0,10,size),
        'Glucose':np.clip(rng.normal(120,30,size),50,230),
        'BloodPressure':np.clip(rng.normal(75,12,size),40,120),
        'SkinThickness':np.clip(rng.normal(25,8,size),5,60),
        'Insulin':rng.lognormal(4.5,.5,size),
        'BMI':np.clip(rng.normal(30,6,size),15,50),
        'DiabetesPedigreeFunction':rng.uniform(.1,1.5,size),
        'Age':rng.integers(21,71,size)})
    probability=expit((frame.Glucose-120)/18+(frame.BMI-30)/6+(frame.Age-45)/20)
    frame['Outcome']=rng.binomial(1,probability)
    # Ölçüm eksikliği örneği: fizyolojik ölçümlerdeki 0, eksik olarak ele alınacak.
    frame.loc[rng.choice(size,24,replace=False),'Glucose']=0
    return frame


def tabular_experiment(seed=42):
    data=synthetic_diabetes(seed)
    X=data.drop(columns='Outcome').copy(); y=data.Outcome
    clinical=['Glucose','BloodPressure','SkinThickness','Insulin','BMI']
    X[clinical]=X[clinical].replace(0,np.nan)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,stratify=y,random_state=seed)
    candidates={
        'dummy':DummyClassifier(strategy='most_frequent'),
        'logistic':LogisticRegression(max_iter=1000,random_state=seed),
        'tree':DecisionTreeClassifier(max_depth=3,min_samples_leaf=8,random_state=seed)}
    folds=StratifiedKFold(4,shuffle=True,random_state=seed)
    pipelines={name:make_pipeline(SimpleImputer(strategy='median'),StandardScaler(),model)
               for name,model in candidates.items()}
    cv={name:cross_val_score(model,Xtr,ytr,cv=folds,scoring='roc_auc').mean()
        for name,model in pipelines.items()}
    chosen=max(cv,key=cv.get)
    model=pipelines[chosen].fit(Xtr,ytr)
    probabilities=model.predict_proba(Xte)[:,list(model.classes_).index(1)]
    prediction=(probabilities>=.5).astype(int)
    return dict(data=data,train=Xtr,test=Xte,y_test=yte,cv=cv,chosen=chosen,model=model,
                probabilities=probabilities,
                metrics=dict(auc=roc_auc_score(yte,probabilities),accuracy=accuracy_score(yte,prediction),
                             f1=f1_score(yte,prediction,zero_division=0)))


def synthetic_series(seed=42):
    """Gerçek COVID verisi olmayan trend/mevsimsellik eğitim serisi."""
    rng=np.random.default_rng(seed); day=np.arange(100)
    return pd.DataFrame({'day':day,'value':100+1.3*day+15*np.sin(day/7)+rng.normal(0,3,100)},
                        index=pd.date_range('2025-01-01',periods=100,name='date'))


def temporal_experiment(seed=42):
    series=synthetic_series(seed)
    frame=series.assign(lag1=series.value.shift(1),lag7=series.value.shift(7)).dropna()
    X=frame[['lag1','lag7','day']]; y=frame.value
    boundary=int(len(frame)*.8)
    Xtr,Xte=X.iloc[:boundary],X.iloc[boundary:]
    ytr,yte=y.iloc[:boundary],y.iloc[boundary:]
    splits=list(TimeSeriesSplit(n_splits=3).split(Xtr))
    models={
        'linear':make_pipeline(StandardScaler(),LinearRegression()),
        'mlp':TransformedTargetRegressor(
            regressor=make_pipeline(StandardScaler(),MLPRegressor(hidden_layer_sizes=(8,),activation='tanh',
                solver='lbfgs',max_iter=3000,alpha=.2,random_state=seed)),
            transformer=StandardScaler())}
    cv={name:float(np.sqrt(-cross_val_score(model,Xtr,ytr,cv=splits,scoring='neg_mean_squared_error').mean()))
        for name,model in models.items()}
    chosen=min(cv,key=cv.get)
    model=models[chosen].fit(Xtr,ytr)
    prediction=model.predict(Xte)
    return dict(series=series,train=Xtr,test=Xte,y_train=ytr,y_test=yte,splits=splits,cv=cv,
                chosen=chosen,model=model,prediction=prediction,
                metrics=regression_metrics(yte,prediction),
                baseline=regression_metrics(yte,Xte.lag1))
