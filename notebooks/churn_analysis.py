import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ===============================
# Veri yukleme
# ===============================
df = pd.read_excel("data/E Commerce Dataset.xlsx", sheet_name="E Comm")

print("Ilk 5 satir:")
print(df.head())

print("\nVeri boyutu:", df.shape)

print("\nVeri bilgisi:")
df.info()

print("\nEksik veri sayilari:")
print(df.isnull().sum())

print("\nTekrar eden satir sayisi:", df.duplicated().sum())

# ===============================
# Veri temizleme
# ===============================
df.columns = df.columns.str.strip().str.lower()

# Tekrar eden satirlari kaldir
df = df.drop_duplicates()

print("\nStandartlastirilmis sutun isimleri:")
print(df.columns.tolist())

missing_ratio = (df.isnull().sum() / len(df)) * 100
print("\nEksik veri oranlari (%):")
print(missing_ratio.sort_values(ascending=False))

missing_cols = [
    "tenure",
    "warehousetohome",
    "hourspendonapp",
    "orderamounthikefromlastyear",
    "couponused",
    "ordercount",
    "daysincelastorder"
]

for col in missing_cols:
    median_value = df[col].median()
    df[col] = df[col].fillna(median_value)

print("\nEksik veriler doldurulduktan sonraki durum:")
print(df.isnull().sum())

# ===============================
# Kategorik deger standardizasyonu
# ===============================
df["preferredpaymentmode"] = df["preferredpaymentmode"].replace({
    "CC": "Credit Card",
    "COD": "Cash on Delivery",
    "E wallet": "E-Wallet"
})

print("\nStandartlastirilmis odeme yontemi dagilimi:")
print(df["preferredpaymentmode"].value_counts())

# ===============================
# Yardimci plot fonksiyonu
# ===============================
def save_and_show(filename):
    plt.tight_layout()
    plt.savefig(f"images/charts/{filename}", dpi=300, bbox_inches="tight")
    plt.show()

# ===============================
# Hedef degisken analizi
# ===============================
print("\nChurn dagilimi (adet):")
print(df["churn"].value_counts())

print("\nChurn dagilimi (%):")
print(df["churn"].value_counts(normalize=True) * 100)

print("\nToplam musteri:", len(df))
print("Churn eden musteri:", df["churn"].sum())

churn_counts = df["churn"].value_counts().sort_index()

plt.figure(figsize=(6, 4))
churn_counts.plot(kind="bar")
plt.title("Churn Dagilimi")
plt.xlabel("Churn (0 = Kalan, 1 = Ayrilan)")
plt.ylabel("Musteri Sayisi")
plt.xticks(rotation=0)
save_and_show("churn_distribution.png")

# ===============================
# Sayisal degisken analizi
# ===============================
print("\nTenure ortalamalari:")
print(df.groupby("churn")["tenure"].mean())

plt.figure(figsize=(6, 4))
df.groupby("churn")["tenure"].mean().plot(kind="bar")
plt.title("Churn vs Tenure")
plt.ylabel("Ortalama Tenure")
plt.xticks([0, 1], ["Kalan", "Ayrilan"], rotation=0)
save_and_show("churn_vs_tenure.png")

print("\nOrderCount ortalamalari:")
print(df.groupby("churn")["ordercount"].mean())

plt.figure(figsize=(6, 4))
df.groupby("churn")["ordercount"].mean().plot(kind="bar")
plt.title("Churn vs OrderCount")
plt.ylabel("Ortalama OrderCount")
plt.xticks([0, 1], ["Kalan", "Ayrilan"], rotation=0)
save_and_show("churn_vs_ordercount.png")

print("\nComplain ortalamalari:")
print(df.groupby("churn")["complain"].mean())

plt.figure(figsize=(6, 4))
df.groupby("churn")["complain"].mean().plot(kind="bar")
plt.title("Churn vs Complain")
plt.ylabel("Ortalama Complain")
plt.xticks([0, 1], ["Kalan", "Ayrilan"], rotation=0)
save_and_show("churn_vs_complain.png")

# ===============================
# Basit riskli musteri profili
# ===============================
high_risk = df[
    (df["tenure"] < df["tenure"].median()) &
    (df["complain"] == 1)
]

print("\nHigh risk musteri sayisi:", len(high_risk))
print("Bu grubun churn orani (%):", high_risk["churn"].mean() * 100)

# ===============================
# Feature engineering
# ===============================
df["complaint_flag"] = np.where(df["complain"] > 0, 1, 0)

# ===============================
# Risk skoru
# ===============================
df["risk_score"] = (
    df["complaint_flag"] * 30 +
    np.where(df["tenure"] < df["tenure"].median(), 20, 0) +
    np.where(df["ordercount"] < df["ordercount"].median(), 20, 0) +
    np.where(df["hourspendonapp"] < df["hourspendonapp"].median(), 20, 0) +
    np.where(df["cashbackamount"] < df["cashbackamount"].median(), 10, 0)
)

print("\nRisk score ozet istatistikleri:")
print(df["risk_score"].describe())

# ===============================
# Risk segmentasyonu
# ===============================
df["risk_segment"] = pd.cut(
    df["risk_score"],
    bins=[-1, 30, 60, 100],
    labels=["Low Risk", "Medium Risk", "High Risk"]
)

segment_churn = pd.crosstab(df["risk_segment"], df["churn"], normalize="index") * 100
print("\nRisk segmentlerine gore churn orani:")
print(segment_churn)

plt.figure(figsize=(7, 4))
segment_churn[1].plot(kind="bar")
plt.title("Risk Segmentlerine Gore Churn Orani")
plt.xlabel("Risk Segmenti")
plt.ylabel("Churn Orani (%)")
plt.xticks(rotation=0)
save_and_show("churn_by_risk_segment.png")

# ===============================
# Kategorik degisken analizi - Odeme yontemi
# ===============================
churn_by_payment = pd.crosstab(df["preferredpaymentmode"], df["churn"], normalize="index") * 100
print("\nOdeme yontemine gore churn orani:")
print(churn_by_payment)

plt.figure(figsize=(8, 4))
churn_by_payment[1].sort_values(ascending=False).plot(kind="bar")
plt.title("Odeme Yontemine Gore Churn Orani")
plt.xlabel("Odeme Yontemi")
plt.ylabel("Churn Orani (%)")
plt.xticks(rotation=45)
save_and_show("churn_by_payment_method.png")

# ===============================
# Korelasyon analizi
# ===============================
numeric_df = df.select_dtypes(include=np.number)
corr = numeric_df.corr()

print("\nKorelasyon matrisi:")
print(corr)

plt.figure(figsize=(12, 8))
plt.imshow(corr, cmap="coolwarm", aspect="auto")
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Korelasyon Matrisi")
save_and_show("correlation_matrix.png")

# ===============================
# Yonetici ozeti
# ===============================
print("\n--- YONETICI OZETI ---")
print("1. Genel churn orani: %{:.2f}".format(df["churn"].mean() * 100))
print("2. Churn eden musterilerin ortalama tenure degeri daha dusuktur.")
print("3. Sikayet eden musterilerde churn orani belirgin sekilde daha yuksektir.")
print("4. Risk segmentasyonu calismaktadir; risk arttikca churn orani artmaktadir.")
print("5. Cash on Delivery ve E-Wallet kullanan musterilerde churn orani daha yuksektir.")

# ===============================
# Temizlenmis veriyi kaydetme
# ===============================
output_path = "cleaned_ecommerce_churn.csv"
df.to_csv(output_path, index=False)
print(f"\nTemizlenmis veri '{output_path}' olarak kaydedildi.")
print(f"Grafikler 'images/charts/' klasorune kaydedildi.")