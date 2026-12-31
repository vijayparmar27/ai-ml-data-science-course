# AI/ML + Data Science: 90-Day Job Course

**For:** a Node.js + TypeScript backend developer who knows Python and FastAPI.
**Time:** 2 to 3 hours per day. **Goal:** job-ready as AI Engineer, ML Engineer or Backend + AI Engineer.

## How to study each day

1. **Learn** (45 min): study the topics. Use the official docs of each library.
2. **Practice** (60–90 min): type the code yourself. Do not copy and paste.
3. **Test** (15 min): answer without looking, then check the answers.
4. **Real use** (5 min): read how companies use it, and write one line in your own notes.

If you score less than 2 of 3, repeat the Learn part next morning.

## Road map

| Phase | Days | Topic |
|---|---|---|
| 1 | 1–10 | Python for data |
| 2 | 11–20 | SQL and statistics |
| 3 | 21–25 | Math for ML |
| 4 | 26–48 | Machine learning |
| 5 | 49–60 | Deep learning with PyTorch |
| 6 | 61–76 | NLP, LLMs, RAG, agents |
| 7 | 77–84 | MLOps and production |
| 8 | 85–90 | Capstone and job preparation |

Your advantage: many ML candidates can train a model but cannot ship it. You already know how to build backends.

---

# Phase 1: Python for Data (Days 1–10)

## Day 1: Setup
- **Learn:** virtual environments, `uv` or `pip`, Jupyter, VS Code notebooks, Git for ML (never commit data or secrets).
- **Practice:** create a project `ml-journey`. Install `numpy pandas matplotlib scikit-learn jupyter`. Push it to GitHub.
- **Test:** (1) Why use a virtual environment? (2) What is a notebook good for? (3) Where do API keys go?
- **Answers:** (1) Separate package versions per project. (2) Exploring data step by step. (3) Environment variables or a secret manager.
- **Real use:** teams explore in notebooks, then move working code into `.py` modules.

## Day 2: Python for a TypeScript developer
- **Learn:** list and dict comprehensions, generators, decorators, type hints, dataclasses, Pydantic, context managers.
- **Practice:** read a large file with a generator and count words. Validate records with Pydantic.
- **Test:** (1) Python version of `arr.filter().map()`? (2) What does `yield` do? (3) Are type hints enforced at runtime?
- **Answers:** (1) `[f(x) for x in arr if cond(x)]`. (2) Returns values one at a time. (3) No. Pydantic validates, like Zod.
- **Real use:** generators process files too large for memory.

## Day 3: NumPy basics
- **Learn:** arrays, shape, dtype, indexing, slicing, vectorized operations.
- **Practice:** create a 100×3 array of random marks. Find the mean per column and the top 5 rows.
```python
import numpy as np
rng = np.random.default_rng(42)
marks = rng.integers(0, 101, size=(100, 3))
print(marks.mean(axis=0))
print(marks[marks.sum(axis=1).argsort()[-5:]])
```
- **Test:** (1) What is `axis=0`? (2) Why is NumPy faster than a loop? (3) Shape of 4 rows and 2 columns?
- **Answers:** (1) Calculate down the rows, one result per column. (2) Work runs in compiled code on typed memory. (3) `(4, 2)`.
- **Real use:** images, audio and embeddings are all arrays.

## Day 4: Broadcasting and reshaping
- **Learn:** broadcasting rules, `reshape`, `concatenate`, boolean masks.
- **Practice:** normalize each column (subtract mean, divide by standard deviation) with no loop.
- **Test:** (1) Can shape `(5,3)` add to `(3,)`? (2) What does `reshape(-1, 1)` do? (3) How to select values above 10?
- **Answers:** (1) Yes. (2) Makes one column. (3) `a[a > 10]`.
- **Real use:** feature scaling before model training.

## Day 5: Pandas basics
- **Learn:** Series, DataFrame, `read_csv`, `head`, `info`, `describe`, `loc`, `iloc`.
- **Practice:** load the Titanic dataset (Kaggle). Answer 5 questions about passengers.
- **Test:** (1) `loc` vs `iloc`? (2) Which method shows missing counts and types? (3) How to filter age above 30?
- **Answers:** (1) Label vs position. (2) `info()`. (3) `df[df["Age"] > 30]`.
- **Real use:** first look at any client or company dataset.

## Day 6: Data cleaning
- **Learn:** missing values, duplicates, wrong types, outliers.
- **Practice:** clean Titanic. Write a function `clean(df)` that returns a new DataFrame.
- **Test:** (1) When to use median and not mean? (2) Method to remove duplicates? (3) Should you always delete outliers?
- **Answers:** (1) Skewed data or outliers. (2) `drop_duplicates()`. (3) No. First check if they are real.
- **Real use:** a large part of real data work is cleaning.

## Day 7: Group, merge, pivot
- **Learn:** `groupby`, `agg`, `merge`, `concat`, `pivot_table`.
- **Practice:** make `users` and `orders` tables. Find revenue per user and per month.
- **Test:** (1) Which join keeps all left rows? (2) pandas equal of SQL `GROUP BY`? (3) Why check row count after merge?
- **Answers:** (1) Left join. (2) `groupby`. (3) Duplicate keys can multiply rows.
- **Real use:** customer reports and building model features.

## Day 8: Dates, text, APIs
- **Learn:** `to_datetime`, `.dt`, `.str`, `resample`, reading JSON from an API.
- **Practice:** fetch data from a public API, save it as Parquet (install `pyarrow`), make weekly totals.
- **Test:** (1) Why Parquet over CSV? (2) How to get the month? (3) What does `resample("W")` do?
- **Answers:** (1) Smaller, faster, keeps types. (2) `df["d"].dt.month`. (3) Groups time data by week.
- **Real use:** daily jobs that collect logs and sales data.

## Day 9: Visualization
- **Learn:** Matplotlib, Seaborn: histogram, box, bar, line, scatter, heatmap.
- **Practice:** make 6 charts from Titanic. Write one finding under each.
- **Test:** which chart for (1) distribution, (2) trend over time, (3) two numeric variables?
- **Answers:** (1) Histogram. (2) Line. (3) Scatter.
- **Real use:** explaining results to managers who do not code.

## Day 10: Project 1, exploratory data analysis
- **Learn:** the EDA flow: question, load, clean, analyze, chart, conclude.
- **Practice:** choose an e-commerce or IPL dataset. Publish a notebook with a clear README.
- **Test:** (1) What question did you answer? (2) What data problem did you find? (3) What action would you suggest?
- **Pass:** you can explain all three in 2 minutes.
- **Real use:** this is the daily work of a data analyst.

---

# Phase 2: SQL and Statistics (Days 11–20)

## Day 11: SQL for analysis
- **Learn:** `SELECT`, `WHERE`, `ORDER BY`, `CASE`, `NULL` handling. Use DuckDB or PostgreSQL.
- **Practice:** load a CSV into DuckDB and write 10 queries.
- **Test:** (1) How to test for NULL? (2) What does `COALESCE` do? (3) `WHERE` vs `HAVING`?
- **Answers:** (1) `IS NULL`. (2) Returns the first non-null value. (3) Filters rows vs filters groups.
- **Real use:** most company data lives in SQL databases.

## Day 12: Joins, grouping, CTEs
- **Learn:** all join types, aggregates, subqueries, `WITH`.
- **Practice:** find the top 3 customers and customers with no orders.
- **Test:** (1) How to find rows with no match? (2) What is a CTE? (3) `COUNT(*)` vs `COUNT(col)`?
- **Answers:** (1) Left join, then `WHERE right.id IS NULL`. (2) A named temporary query. (3) The second skips NULLs.
- **Real use:** building training datasets from many tables.

## Day 13: Window functions
- **Learn:** `ROW_NUMBER`, `RANK`, `LAG`, running totals, `PARTITION BY`.
- **Practice:** latest order per user; month-over-month growth.
- **Test:** (1) Window vs `GROUP BY`? (2) What does `LAG` do? (3) `RANK` vs `DENSE_RANK`?
- **Answers:** (1) Window keeps every row. (2) Reads the previous row. (3) `RANK` leaves gaps after ties.
- **Real use:** very common in data interviews.

## Day 14: Descriptive statistics
- **Learn:** mean, median, mode, variance, standard deviation, percentiles.
- **Practice:** calculate them by hand for 10 numbers, then check with NumPy.
- **Test:** (1) Which resists outliers? (2) What does high standard deviation mean? (3) What is P95?
- **Answers:** (1) Median. (2) Values are spread out. (3) 95% of values are at or below it.
- **Real use:** API latency is tracked with P95 and P99.

## Day 15: Probability
- **Learn:** conditional probability, independence, Bayes theorem.
- **Practice:** 1% of emails are fraud. A filter catches 90% of fraud and wrongly flags 5% of good mail. Find the chance a flagged mail is fraud.
- **Test:** (1) Write Bayes theorem. (2) Result of the practice? (3) Why is it so low?
- **Answers:** (1) P(A|B) = P(B|A)P(A)/P(B). (2) About 15%. (3) Fraud is rare, so false alarms are many.
- **Real use:** fraud and medical screening.

## Day 16: Distributions
- **Learn:** normal, binomial, Poisson, uniform, long-tail; central limit theorem.
- **Practice:** simulate each with NumPy and plot it.
- **Test:** (1) Which models requests per minute? (2) Which models success count in n tries? (3) What does the central limit theorem say?
- **Answers:** (1) Poisson. (2) Binomial. (3) Means of large independent samples become close to normal (finite variance).
- **Real use:** capacity planning and anomaly alerts.

## Day 17: Sampling and confidence intervals
- **Learn:** population, sample, sampling bias, standard error, bootstrap.
- **Practice:** bootstrap a 95% interval for average order value.
- **Test:** (1) What happens to the interval with more data? (2) Example of sampling bias? (3) What is bootstrap?
- **Answers:** (1) It gets narrower. (2) Surveying only active users. (3) Resampling your data with replacement.
- **Real use:** saying how sure you are about a number.

## Day 18: Hypothesis testing and A/B tests
- **Learn:** null hypothesis, p-value, type I and II errors, sample size, t-test, chi-square.
- **Practice:** compare two button designs using `scipy.stats`.
- **Test:** (1) What is a p-value? (2) What is a type I error? (3) Why not stop a test early when it looks good?
- **Answers:** (1) Chance of a result this extreme if the null is true. (2) False positive. (3) Repeated peeking raises false positives.
- **Real use:** product teams decide launches with A/B tests.

## Day 19: Correlation and causation
- **Learn:** Pearson, Spearman, confounders, Simpson's paradox.
- **Practice:** plot a correlation heatmap and find one misleading relation.
- **Test:** (1) Range of correlation? (2) What is a confounder? (3) How to prove cause?
- **Answers:** (1) −1 to 1. (2) A hidden factor affecting both. (3) Best way: a randomized experiment.
- **Real use:** stops wrong business decisions.

## Day 20: Project 2 and phase test
- **Practice:** use SQL + Python on a sales database. Report 3 findings with intervals or tests.
- **Test:** (1) Write a query for second highest salary. (2) Mean or median for income? (3) Does p = 0.03 mean 97% chance you are right?
- **Answers:** (1) `SELECT MAX(s) FROM e WHERE s < (SELECT MAX(s) FROM e);` (2) Median. (3) No.
- **Real use:** a typical take-home interview task.

---

# Phase 3: Math for ML (Days 21–25)

## Day 21: Vectors
- **Learn:** vector addition, dot product, length, cosine similarity.
- **Practice:** write `cosine(a, b)` in NumPy.
- **Test:** (1) Dot product of [1,2] and [3,4]? (2) Cosine of same direction? (3) Of right angle?
- **Answers:** (1) 11. (2) 1. (3) 0.
- **Real use:** semantic search compares vectors.

## Day 22: Matrices
- **Learn:** matrix multiplication, transpose, identity, inverse (idea only).
- **Practice:** multiply matrices by hand and with `@`.
- **Test:** (1) Result shape of (3×4)(4×2)? (2) Is AB always equal to BA? (3) What is transpose?
- **Answers:** (1) 3×2. (2) No. (3) Swap rows and columns.
- **Real use:** every neural network layer is a matrix multiplication.

## Day 23: Derivatives
- **Learn:** slope, partial derivative, gradient, chain rule.
- **Practice:** differentiate x², 3x+2 and (2x+1)². Check numerically.
- **Test:** (1) Derivative of x²? (2) What does the gradient point to? (3) Why is the chain rule important?
- **Answers:** (1) 2x. (2) Steepest increase. (3) Backpropagation uses it.
- **Real use:** how models know which way to change.

## Day 24: Gradient descent
- **Learn:** loss, learning rate, epochs, batches, local minima.
- **Practice:** minimize (w−5)².
```python
w, lr = 0.0, 0.1
for _ in range(100):
    w -= lr * 2 * (w - 5)
print(w)  # close to 5
```
- **Test:** (1) Learning rate too high? (2) Too low? (3) Why subtract the gradient?
- **Answers:** (1) Loss can jump or grow. (2) Very slow. (3) We want loss to go down.
- **Real use:** this trains linear models and large neural networks.

## Day 25: Linear regression from scratch
- **Practice:** fit `y = wx + b` using only NumPy and mean squared error.
- **Test:** (1) Write MSE. (2) Which values are learned? (3) Is learning rate learned?
- **Answers:** (1) Average of (actual − predicted)². (2) w and b. (3) No, it is a hyperparameter.
- **Real use:** helps you debug when a library gives bad results.

---

# Phase 4: Machine Learning (Days 26–48)

## Day 26: ML workflow
- **Learn:** supervised vs unsupervised, regression vs classification, features, labels, baseline.
- **Practice:** convert 5 business problems into ML problem types. Train a `DummyRegressor`.
- **Test:** (1) Price prediction type? (2) Spam detection type? (3) Why a baseline?
- **Answers:** (1) Regression. (2) Classification. (3) To prove your model adds value.
- **Real use:** first ask if a simple rule is enough.

## Day 27: Data splitting and leakage
- **Learn:** train, validation, test; stratify; time-based split; data leakage.
- **Practice:** split data and create a leakage bug on purpose, then fix it.
- **Test:** (1) Use of the test set? (2) Fit a scaler on which data? (3) How to split time data?
- **Answers:** (1) Final check only. (2) Training data only. (3) Past for training, future for testing.
- **Real use:** leakage gives great demo scores and bad production results.

## Day 28: Linear regression with scikit-learn
- **Practice:** predict California house values.
```python
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

X, y = fetch_california_housing(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=42)
model = LinearRegression().fit(X_tr, y_tr)
print(model.score(X_te, y_te))  # R²
```
- **Test:** (1) What does `fit` do? (2) What is a coefficient? (3) Main assumption?
- **Answers:** (1) Learns parameters. (2) Change in prediction per unit of a feature, others fixed. (3) Relation is linear in the parameters.
- **Real use:** demand and price estimation.

## Day 29: Regression metrics
- **Learn:** MAE, MSE, RMSE, R², residual plots.
- **Practice:** evaluate Day 28 and plot residuals.
- **Test:** (1) Which punishes big errors more? (2) Can R² be negative? (3) A pattern in residuals means?
- **Answers:** (1) RMSE. (2) Yes. (3) The model misses something.
- **Real use:** report error in business units, such as rupees.

## Day 30: Overfitting and regularization
- **Learn:** bias vs variance, Ridge (L2), Lasso (L1).
- **Practice:** fit polynomial degree 1, 4, 15 and compare errors.
- **Test:** (1) Sign of overfitting? (2) Which can set weights to zero? (3) Fix for underfitting?
- **Answers:** (1) Good train score, poor validation score. (2) Lasso. (3) Better features or a stronger model.
- **Real use:** models must work on new users, not only old ones.

## Day 31: Logistic regression
- **Learn:** sigmoid, probability, decision threshold, log loss.
- **Practice:** predict breast cancer dataset labels; try thresholds 0.3, 0.5, 0.7.
- **Test:** (1) Is it for regression? (2) Output range of sigmoid? (3) Lower threshold does what?
- **Answers:** (1) No, classification. (2) 0 to 1. (3) More positives: recall same or higher.
- **Real use:** credit risk and churn scoring.

## Day 32: Classification metrics
- **Learn:** confusion matrix, precision, recall, F1, ROC-AUC, PR-AUC.
- **Practice:** 80 true positives, 20 false positives, 40 false negatives. Calculate precision, recall, F1.
- **Test:** (1) Precision? (2) Recall? (3) Which matters more for disease screening?
- **Answers:** (1) 0.80. (2) 0.67. F1 is about 0.73. (3) Usually recall.
- **Real use:** accuracy is misleading for rare events.

## Day 33: Preprocessing and pipelines
- **Learn:** imputation, scaling, one-hot encoding, `Pipeline`, `ColumnTransformer`.
- **Practice:** build one pipeline for Titanic and save it with `joblib`.
- **Test:** (1) Why pipelines? (2) How to handle unknown categories? (3) Is it safe to load any joblib file?
- **Answers:** (1) Same steps in training and serving, less leakage. (2) `handle_unknown="ignore"`. (3) No. It can run code.
- **Real use:** the pipeline is what you deploy.

## Day 34: Feature engineering
- **Learn:** ratios, counts, date parts, binning, log transform.
- **Practice:** add 5 features and measure each one's effect.
- **Test:** (1) When to use log transform? (2) Example of a customer feature? (3) Can a feature use future data?
- **Answers:** (1) Skewed positive values. (2) Days since last order. (3) No.
- **Real use:** good features often beat complex models.

## Day 35: Cross-validation
- **Learn:** k-fold, stratified, group and time series splits.
- **Practice:** compare two models with 5-fold.
- **Test:** (1) Why k-fold? (2) Same patient in many rows: which split? (3) What to report?
- **Answers:** (1) More reliable estimate. (2) `GroupKFold`. (3) Mean and spread.
- **Real use:** fair model comparison.

## Day 36: KNN and Naive Bayes
- **Practice:** train both; try k = 1, 5, 25.
- **Test:** (1) Why scale for KNN? (2) Effect of k = 1? (3) Why is Naive Bayes "naive"?
- **Answers:** (1) It uses distance. (2) Overfits. (3) Assumes features are independent given the class.
- **Real use:** simple spam filters and similar-item lookup.

## Day 37: Decision trees
- **Learn:** splits, Gini, entropy, depth, pruning.
- **Practice:** train and plot a tree with `max_depth=3`.
- **Test:** (1) Need scaling? (2) Deep tree risk? (3) Benefit?
- **Answers:** (1) No. (2) Overfitting. (3) Easy to explain.
- **Real use:** loan and support-routing rules.

## Day 38: Random forest
- **Learn:** bagging, random features, out-of-bag score, permutation importance.
- **Practice:** compare with one tree.
- **Test:** (1) Why better than one tree? (2) Can trees train in parallel? (3) Main cost?
- **Answers:** (1) Lower variance. (2) Yes. (3) Memory and prediction time.
- **Real use:** strong first model for table data.

## Day 39: Gradient boosting
- **Learn:** XGBoost, LightGBM, early stopping.
- **Practice:** beat your random forest score.
- **Test:** (1) Boosting vs bagging? (2) Use of early stopping? (3) Smaller learning rate needs?
- **Answers:** (1) Boosting adds trees that fix errors; bagging averages independent trees. (2) Stops overfitting. (3) More trees.
- **Real use:** a top choice for tabular data in industry.

## Day 40: Imbalanced data
- **Learn:** class weights, SMOTE, threshold tuning.
- **Practice:** credit card fraud dataset; compare by PR-AUC.
- **Test:** (1) 99% accuracy with 1% fraud: good? (2) Apply SMOTE where? (3) Easiest first fix?
- **Answers:** (1) Not necessarily. Predicting "no fraud" gets it. (2) Training folds only. (3) Class weights or threshold.
- **Real use:** fraud, defects, rare disease.

## Day 41: Hyperparameter tuning
- **Learn:** grid search, random search, Optuna.
- **Practice:** tune LightGBM with 30 trials.
- **Test:** (1) Parameter vs hyperparameter? (2) Random vs grid? (3) Tune on test set?
- **Answers:** (1) Learned vs chosen by you. (2) Random often finds good values with fewer trials. (3) Never.
- **Real use:** improve a model within a compute budget.

## Day 42: Explainability and fairness
- **Learn:** feature importance, SHAP, bias between groups.
- **Practice:** explain 3 single predictions with SHAP.
- **Test:** (1) Why explain? (2) Does removing the gender column remove bias? (3) Does importance prove cause?
- **Answers:** (1) Trust, debugging, rules. (2) No, other columns can act as proxies. (3) No.
- **Real use:** banks may need to explain a rejection.

## Day 43: Clustering
- **Learn:** k-means, elbow method, silhouette, DBSCAN.
- **Practice:** segment customers by recency, frequency, money.
- **Test:** (1) Labels needed? (2) Scale first? (3) Who names the clusters?
- **Answers:** (1) No. (2) Yes. (3) You, using business meaning.
- **Real use:** marketing segments.

## Day 44: Dimensionality reduction
- **Learn:** PCA, explained variance, t-SNE and UMAP for viewing.
- **Practice:** reduce the digits dataset to 2D and plot.
- **Test:** (1) What does PCA keep? (2) Scale first? (3) Can you read exact distances in t-SNE?
- **Answers:** (1) Directions with most variance. (2) Usually yes. (3) No.
- **Real use:** compression and visualizing embeddings.

## Day 45: Anomaly detection
- **Learn:** z-score, IQR, Isolation Forest.
- **Practice:** find strange values in server logs.
- **Test:** (1) When to use it? (2) Is every anomaly bad? (3) Main problem in production?
- **Answers:** (1) Few or no labels. (2) No. (3) Too many false alerts.
- **Real use:** monitoring your own backend.

## Day 46: Time series
- **Learn:** trend, seasonality, lag features, rolling average, walk-forward test.
- **Practice:** forecast daily sales; compare with "same day last week".
- **Test:** (1) Random split allowed? (2) What is seasonality? (3) What is a naive forecast?
- **Answers:** (1) No. (2) A repeating pattern. (3) Repeat a past value.
- **Real use:** inventory and traffic planning.

## Day 47: Recommendation systems
- **Learn:** popularity, content-based, collaborative filtering, cold start, precision@k.
- **Practice:** build a movie recommender with MovieLens.
- **Test:** (1) What is cold start? (2) Content-based uses? (3) What is precision@10?
- **Answers:** (1) New user or item with no history. (2) Item features. (3) Share of the top 10 that are relevant.
- **Real use:** shops, video and music apps.

## Day 48: Project 3, churn prediction
- **Practice:** pipeline + 3 models + metrics + SHAP + saved model + README.
- **Test:** (1) Why this metric? (2) How did you prevent leakage? (3) What does a false negative cost?
- **Pass:** you can defend every choice.
- **Real use:** a very common business ML problem.

---

# Phase 5: Deep Learning (Days 49–60)

## Day 49: Neural networks
- **Learn:** neuron, layer, ReLU, sigmoid, softmax.
- **Practice:** write one forward pass in NumPy.
- **Test:** (1) Why activation functions? (2) Softmax output sums to? (3) Common hidden activation?
- **Answers:** (1) Add non-linearity. (2) 1. (3) ReLU or a variant.
- **Real use:** base of vision, speech and LLMs.

## Day 50: Backpropagation
- **Practice:** compute gradients for a 2-layer network by hand once.
- **Test:** (1) What does it compute? (2) Which rule? (3) Does it update weights itself?
- **Answers:** (1) Gradient of loss for each weight. (2) Chain rule. (3) No, the optimizer does.
- **Real use:** helps debug training problems.

## Day 51: PyTorch tensors
- **Learn:** tensors, GPU device, autograd. Use Google Colab for a GPU.
```python
import torch
x = torch.tensor(3.0, requires_grad=True)
(x ** 2).backward()
print(x.grad)  # tensor(6.)
```
- **Practice:** repeat Day 24 with autograd.
- **Test:** (1) What is autograd? (2) How to check for GPU? (3) Tensor vs NumPy array?
- **Answers:** (1) Automatic gradients. (2) `torch.cuda.is_available()`. (3) Tensors also run on GPU and track gradients.
- **Real use:** PyTorch is widely used in industry and research.

## Day 52: Training loop
- **Practice:** train on Fashion-MNIST (install `torchvision`).
```python
for xb, yb in loader:
    optimizer.zero_grad()
    loss = loss_fn(model(xb), yb)
    loss.backward()
    optimizer.step()
```
- **Test:** (1) Why `zero_grad`? (2) Order after loss? (3) What input does `CrossEntropyLoss` expect?
- **Answers:** (1) Gradients add up. (2) `backward`, then `step`. (3) Raw logits.
- **Real use:** the core of all model training.

## Day 53: Data loaders and evaluation
- **Learn:** `Dataset`, `DataLoader`, `model.eval()`, `torch.no_grad()`, saving `state_dict`.
- **Practice:** write a custom Dataset for a CSV.
- **Test:** (1) What does `eval()` change? (2) Why `no_grad`? (3) Why shuffle training data?
- **Answers:** (1) Dropout and batch norm behavior. (2) Saves memory and time. (3) Avoids order effects.
- **Real use:** serving code must use eval mode.

## Day 54: Better training
- **Learn:** Adam, AdamW, dropout, batch norm, early stopping, learning rate schedule.
- **Practice:** improve Day 52; keep a results table.
- **Test:** (1) What does dropout do? (2) Loss is NaN, first check? (3) First debugging trick?
- **Answers:** (1) Randomly turns off units in training. (2) Learning rate and input data. (3) Overfit one small batch.
- **Real use:** saves GPU cost.

## Day 55: CNNs
- **Learn:** convolution, filters, pooling.
- **Practice:** build a small CNN for CIFAR-10.
- **Test:** (1) Why CNN for images? (2) What is a filter? (3) What does pooling do?
- **Answers:** (1) Uses local patterns and shared weights. (2) Small learned pattern detector. (3) Shrinks feature maps.
- **Real use:** quality inspection, document scanning.

## Day 56: Transfer learning
- **Practice:** fine-tune a pretrained ResNet on your own 3 classes.
- **Test:** (1) Benefit? (2) What is freezing? (3) What do you replace?
- **Answers:** (1) Less data and time. (2) Weights do not update. (3) The final classification layer.
- **Real use:** the normal approach for company vision tasks.

## Day 57: Vision tasks
- **Learn:** classification, detection, segmentation, OCR.
- **Practice:** run a pretrained object detector and an OCR tool.
- **Test:** (1) Detection output? (2) Segmentation output? (3) OCR use?
- **Answers:** (1) Boxes and classes. (2) A class per pixel. (3) Text from images.
- **Real use:** invoice and ID card processing.

## Day 58: Sequences
- **Learn:** RNN, LSTM, why transformers mostly replaced them for text.
- **Practice:** run a small LSTM on a sine wave.
- **Test:** (1) What is sequential data? (2) RNN weakness? (3) Transformer advantage?
- **Answers:** (1) Order matters. (2) Hard to keep long-range information. (3) Parallel training and attention.
- **Real use:** sensor data; interview background.

## Day 59: Experiment tracking
- **Learn:** MLflow or Weights & Biases, random seeds, data versions.
- **Practice:** log parameters, metrics and model for 5 runs.
- **Test:** (1) What to log? (2) Why set a seed? (3) Does a seed guarantee identical GPU results?
- **Answers:** (1) Code, data, parameters, metrics. (2) Repeatability. (3) Not always.
- **Real use:** answers "which model is in production?"

## Day 60: Project 4, image classifier
- **Practice:** train, evaluate, serve with FastAPI image upload.
- **Test:** (1) Where does the model load? (2) How do you check file input? (3) Which class is weakest?
- **Answers:** (1) Once at startup, not per request. (2) Type, size, decode errors. (3) From your confusion matrix.
- **Real use:** your first deployable deep learning service.

---

# Phase 6: NLP, LLMs, RAG, Agents (Days 61–76)

## Day 61: Text basics
- **Learn:** cleaning, tokenization, bag of words, TF-IDF.
- **Practice:** sentiment classifier with TF-IDF + logistic regression.
- **Test:** (1) What is a token? (2) What does TF-IDF raise? (3) Why keep this baseline?
- **Answers:** (1) A piece of text the model reads. (2) Words frequent in a document but rare overall. (3) Cheap and fast.
- **Real use:** ticket classification.

## Day 62: Embeddings
- **Practice:** install `sentence-transformers`.
```python
from sentence_transformers import SentenceTransformer
m = SentenceTransformer("all-MiniLM-L6-v2")
v = m.encode(["reset password", "forgot my login", "pizza menu"],
             normalize_embeddings=True)
print(v @ v.T)
```
- **Test:** (1) What is an embedding? (2) Which two should be closest? (3) Can you mix vectors from two models?
- **Answers:** (1) A vector that carries meaning. (2) The first two. (3) No.
- **Real use:** semantic search and duplicate detection.

## Day 63: Attention and transformers
- **Learn:** query, key, value, self-attention, positions, encoder vs decoder.
- **Practice:** write scaled dot-product attention in NumPy.
- **Test:** (1) What does attention do? (2) Why positional information? (3) What does an LLM predict?
- **Answers:** (1) Weighs which tokens matter. (2) Attention alone ignores order. (3) The next token.
- **Real use:** the design behind modern LLMs.

## Day 64: Hugging Face
- **Learn:** `pipeline`, tokenizers, model cards, licenses.
- **Practice:** try summarization, NER and classification models.
- **Test:** (1) What is a model card? (2) Why check license? (3) What is inference?
- **Answers:** (1) Notes on use and limits. (2) Some limit commercial use. (3) Using a trained model.
- **Real use:** self-hosting for privacy.

## Day 65: LLM APIs
- **Learn:** system and user messages, context window, temperature, streaming, retries, cost.
- **Practice:** call one LLM API from Python and TypeScript. Keep the model name in an environment variable.
- **Test:** (1) Lower temperature gives? (2) Does the API remember past calls by itself? (3) What to do on rate limit?
- **Answers:** (1) Less random output. (2) Basic chat calls usually do not; send history. (3) Retry with backoff.
- **Real use:** chat and writing features in products.

## Day 66: Prompting
- **Learn:** clear task, context, examples, output format, breaking big tasks into steps.
- **Practice:** build 20 test inputs and compare 3 prompts.
- **Test:** (1) What are few-shot examples? (2) How to know a prompt is better? (3) Should prompts be in Git?
- **Answers:** (1) Examples inside the prompt. (2) Measure on a fixed test set. (3) Yes.
- **Real use:** support reply and data extraction.

## Day 67: Structured output and tool calling
- **Learn:** JSON schema, Pydantic and Zod validation, tool calls.
- **Practice:** extract invoice fields; add a `get_order_status` tool.
- **Test:** (1) Who runs the tool? (2) Why validate output? (3) How to protect a delete action?
- **Answers:** (1) Your code. (2) It can be wrong or malformed. (3) Permission checks and human approval.
- **Real use:** connecting LLMs to your backend. Your strongest area.

## Day 68: Vector databases
- **Learn:** chunks, metadata filters, ANN index, pgvector, Qdrant.
- **Practice:** store 500 chunks in pgvector and search.
- **Test:** (1) What does ANN trade? (2) Why metadata? (3) Why pgvector?
- **Answers:** (1) Some accuracy for speed. (2) Filtering and permissions. (3) Vectors stay in PostgreSQL.
- **Real use:** company document search.

## Day 69: RAG basics
- **Learn:** load → chunk → embed → retrieve → answer with sources.
- **Practice:** build "chat with PDF" without a framework.
- **Test:** (1) Why RAG? (2) Chunk too large? (3) Does RAG stop all wrong answers?
- **Answers:** (1) Gives the model your current data. (2) Noisy retrieval and higher cost. (3) No.
- **Real use:** internal knowledge assistants.

## Day 70: Better RAG
- **Learn:** hybrid search (keyword + vector), reranking, query rewriting, chunking choices.
- **Practice:** add hybrid search and a reranker; compare.
- **Test:** (1) When does keyword search win? (2) What does a reranker do? (3) Where to check document permission?
- **Answers:** (1) IDs, error codes, names. (2) Reorders results by relevance. (3) At retrieval, before the LLM sees text.
- **Real use:** this separates a demo from a product.

## Day 71: LLM evaluation
- **Learn:** golden dataset, retrieval recall, faithfulness, LLM-as-judge.
- **Practice:** write 50 questions with expected answers and score your RAG.
- **Test:** (1) Retrieval failed or generation failed: how to tell? (2) Trust the judge model fully? (3) When to run evals?
- **Answers:** (1) Check if the right chunk was retrieved. (2) No, compare with human labels. (3) After every change.
- **Real use:** like unit tests for AI features. A very valuable skill.

## Day 72: Agents
- **Learn:** loop of think, call tool, observe; step limits; when not to use an agent.
- **Practice:** build a small agent with 3 tools in plain Python.
- **Test:** (1) Agent vs fixed workflow? (2) Why a step limit? (3) Which is easier to test?
- **Answers:** (1) The model chooses the next step. (2) Stops loops and cost. (3) Workflow.
- **Real use:** support and operations automation.

## Day 73: Frameworks and MCP
- **Learn:** LangGraph or LlamaIndex; Model Context Protocol (standard way to connect tools to AI apps).
- **Practice:** rebuild Day 72 with LangGraph; write one MCP server in TypeScript.
- **Test:** (1) Why learn plain code first? (2) What does MCP standardize? (3) When is a framework useful?
- **Answers:** (1) You can debug what is inside. (2) Access to tools and data. (3) State, branching, resume.
- **Real use:** your TypeScript skill is a plus here.

## Day 74: Fine-tuning
- **Learn:** prompt vs RAG vs fine-tune; LoRA, QLoRA, quantization.
- **Practice:** fine-tune a small open model on 200+ examples in Colab.
- **Test:** (1) New facts that change daily: RAG or fine-tune? (2) Fine-tune is good for? (3) What does LoRA train?
- **Answers:** (1) RAG. (2) Style, format, narrow tasks. (3) Small added weight matrices.
- **Real use:** cheaper small models for repeated tasks.

## Day 75: AI safety and security
- **Learn:** hallucination, prompt injection, private data, output handling, limits.
- **Practice:** attack your own RAG with a malicious document.
- **Test:** (1) What is prompt injection? (2) Is a system prompt a security wall? (3) Best protection for tools?
- **Answers:** (1) Input that tries to change the model's instructions. (2) No. (3) Least permission, enforced in code.
- **Real use:** required before any company launch.

## Day 76: Project 5, RAG assistant
- **Practice:** login, upload, streaming chat, sources, evals. Node.js for the API, FastAPI for AI.
- **Test:** (1) Your eval score? (2) Cost per question? (3) Biggest failure type?
- **Pass:** all three answered with numbers or examples.
- **Real use:** your main portfolio project.

---

# Phase 7: MLOps and Production (Days 77–84)

## Day 77: Model serving
- **Practice:**
```python
from contextlib import asynccontextmanager
import joblib, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    models["churn"] = joblib.load("model.joblib")
    yield

app = FastAPI(lifespan=lifespan)

class Customer(BaseModel):
    tenure: int
    monthly_charges: float

@app.post("/predict")
def predict(c: Customer):
    df = pd.DataFrame([c.model_dump()])
    p = models["churn"].predict_proba(df)[0, 1]
    return {"churn_probability": float(p)}
```
- **Test:** (1) Why load at startup? (2) Why `def` and not `async def` here? (3) Batch or real-time for a nightly report?
- **Answers:** (1) Speed. (2) CPU work would block the event loop; FastAPI runs `def` in a thread pool. (3) Batch.
- **Real use:** this is how other services use your model. Train the model on the same column names.

## Day 78: Node.js integration
- **Practice:** call the Python service from TypeScript with timeout, retry and Zod validation. Add a queue for slow jobs.
- **Test:** (1) Why a separate Python service? (2) Why a queue? (3) What if the model service is down?
- **Answers:** (1) Separate libraries and scaling. (2) Long jobs should not hold requests. (3) Return a fallback or clear error.
- **Real use:** a common company architecture.

## Day 79: Docker
- **Practice:** Dockerfile for the service; Compose with API, database.
- **Test:** (1) Why Docker? (2) Why pin versions? (3) Secrets inside the image?
- **Answers:** (1) Same environment everywhere. (2) Repeatable builds, safe model loading. (3) Never.
- **Real use:** standard deployment unit.

## Day 80: Testing and CI/CD
- **Learn:** `pytest`, data schema tests, model quality gate, GitHub Actions.
- **Practice:** fail the pipeline if the score drops below a limit.
- **Test:** (1) What to test besides code? (2) What is a quality gate? (3) What is a smoke test?
- **Answers:** (1) Data and model quality. (2) Minimum score to release. (3) Quick check that the service works.
- **Real use:** stops bad models from shipping.

## Day 81: Pipelines and model registry
- **Learn:** ETL, scheduling (Airflow or Prefect), MLflow registry, DVC.
- **Practice:** scheduled flow: fetch, clean, train, evaluate, register.
- **Test:** (1) What is ETL? (2) What is a registry? (3) Why make jobs idempotent?
- **Answers:** (1) Extract, transform, load. (2) Versioned model store. (3) Retries must not duplicate data.
- **Real use:** automatic retraining.

## Day 82: Cloud
- **Learn:** choose one (AWS, Azure, GCP): storage, compute, container service, managed ML.
- **Practice:** deploy your service. Set a budget alert first.
- **Test:** (1) Where do datasets go? (2) Need GPU for a small scikit-learn model? (3) Biggest cost risk?
- **Answers:** (1) Object storage. (2) Usually no. (3) Idle resources, especially GPUs.
- **Real use:** job descriptions often ask for one cloud.

## Day 83: Monitoring
- **Learn:** latency, errors, data drift, concept drift, LLM tracing, token cost.
- **Practice:** log inputs safely and make a drift report.
- **Test:** (1) Data drift? (2) Concept drift? (3) Why can accuracy be unknown at first?
- **Answers:** (1) Input distribution changes. (2) Input–output relation changes. (3) True labels arrive late.
- **Real use:** models get worse silently.

## Day 84: ML system design
- **Learn:** goal, data, features, model, serving, scale, monitoring.
- **Practice:** design a fraud detector and a support chatbot on paper.
- **Test:** (1) First question to ask? (2) How to roll out safely? (3) Where can features differ?
- **Answers:** (1) Business goal and success metric. (2) Shadow or canary release. (3) Training vs serving code.
- **Real use:** a common interview round.

---

# Phase 8: Capstone and Job (Days 85–90)

## Day 85: Capstone plan
- **Practice:** pick one real problem (example: smart support desk with ticket classifier + RAG). Write goal, metric, data, design.
- **Test:** Can you explain the problem and success number in 30 seconds?

## Day 86: Capstone data and model
- **Practice:** collect data, build a baseline, improve, record results.
- **Test:** How much better than the baseline, and why?

## Day 87: Capstone backend and deploy
- **Practice:** API, Docker, CI, cloud, monitoring.
- **Test:** Can a stranger use your live link without your help?

## Day 88: Portfolio and resume
- **Practice:** 3 strong GitHub projects, each with README, diagram, metrics, demo. Write resume lines like "Built X using Y, improved Z". Use only real numbers.
- **Test:** Does each project show a problem, a result and a limit?

## Day 89: Interview practice
- **Practice:** answer aloud: bias vs variance, precision vs recall, leakage, overfitting, RAG vs fine-tuning, how attention works. Solve 5 SQL and 5 Python problems.
- **Test:** record a mock interview. Fix your 3 weakest answers.

## Day 90: Apply
- **Practice:** apply to 10 roles: AI Engineer, GenAI Developer, ML Engineer, Backend Engineer (AI). Ask for referrals.
- **Test:** do you have a 1-minute introduction connecting your backend work to AI?

---

## After day 90

- Apply every week and keep improving one project.
- Ask about AI features in your current company. Real work experience counts a lot.

## Progress tracker

- [ ] Phase 1: Python for data
- [ ] Phase 2: SQL and statistics
- [ ] Phase 3: Math
- [ ] Phase 4: Machine learning
- [ ] Phase 5: Deep learning
- [ ] Phase 6: LLMs and RAG
- [ ] Phase 7: MLOps
- [ ] Phase 8: Capstone and job