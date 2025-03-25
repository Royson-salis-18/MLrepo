import pandas as pd
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA

def apply_pca(df, n_components=2):
    pca = PCA(n_components=n_components)
    pca_data = pca.fit_transform(df)
    return pd.DataFrame(pca_data, columns=[f'PC{i+1}' for i in range(n_components)])

def apply_lda(df, target, n_components=1):
    lda = LDA(n_components=n_components)
    lda_data = lda.fit_transform(df.drop(columns=[target]), df[target])
    return pd.DataFrame(lda_data, columns=[f'LD{i+1}' for i in range(n_components)])

# Example usage
data = {
    'age': [25, 30, 35, 40],
    'salary': [50000, 60000, 70000, 80000],
    'class': [0, 1, 0, 1]
}

df = pd.DataFrame(data)
pca_df = apply_pca(df.drop(columns=['class']))
lda_df = apply_lda(df, target='class')

print("PCA Transformed DataFrame:")
print(pca_df)
print("\nLDA Transformed DataFrame:")
print(lda_df)
