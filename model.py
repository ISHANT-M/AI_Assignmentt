import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler

# Load dataset
df = pd.read_csv('dataset.csv')
X = df[['Size']]
y = df['Price']

# Add feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train model
model = LinearRegression()
model.fit(X_scaled, y)

# Print accuracy
print("Scaled Linear Regression Accuracy:", model.score(X_scaled, y))import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv('dataset.csv')
X = df[['Size']]
y = df['Price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Print accuracy
print("Linear Regression Accuracy:", model.score(X, y))
