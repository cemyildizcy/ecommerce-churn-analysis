# E-Ticaret Müşteri Terki Analizi ve Risk Segmentasyonu

## Proje Özeti
Bu projede bir e-ticaret veri seti kullanılarak müşteri terk davranışı (**customer churn**) analiz edilmiş ve kural tabanlı bir risk segmentasyonu oluşturulmuştur.

Projenin temel amacı, müşterilerin neden platformu terk ettiğini anlamak, hangi müşteri profillerinin daha riskli olduğunu belirlemek ve müşteri tutundurma stratejilerini destekleyecek iş odaklı içgörüler üretmektir.

Bu çalışma yalnızca temel keşifsel veri analizinden ibaret değildir. Projede ayrıca şu adımlar da yer almaktadır:

- veri temizleme
- eksik veri analizi
- feature engineering
- risk skoru oluşturma
- risk segmentasyonu
- sayısal ve kategorik değişken analizi
- korelasyon analizi
- iş önerileri üretme

---

## İş Problemi
Müşteri kaybı, e-ticaret şirketleri için en kritik problemlerden biridir. Müşteri kaybı doğrudan gelir, kârlılık ve uzun vadeli büyüme üzerinde olumsuz etki yaratır.

Bu projede şu sorulara cevap aranmıştır:

- Hangi müşteri grupları daha çok churn ediyor?
- Tenure, complain davranışı, sipariş sayısı, uygulamada geçirilen süre, cashback miktarı ve ödeme yöntemi gibi değişkenler churn ile ilişkili mi?
- Hangi müşteri segmentlerine öncelikli olarak aksiyon alınmalı?
- Ham müşteri verisi nasıl karar destek içgörülerine dönüştürülebilir?

---

## Veri Seti
Kullanılan veri seti müşteri bazlı e-ticaret davranış bilgileri içermektedir. Veri setindeki bazı temel değişkenler şunlardır:

- tenure
- preferred payment mode
- preferred login device
- city tier
- hour spend on app
- number of registered devices
- preferred order category
- satisfaction score
- marital status
- number of addresses
- complain behavior
- order amount hike from last year
- coupon usage
- order count
- days since last order
- cashback amount

### Hedef Değişken
- `churn`
  - `0` = müşteri platformda kalmış
  - `1` = müşteri churn etmiş

---

## Kullanılan Teknolojiler
- Python
- Pandas
- NumPy
- Matplotlib

---

## Proje Akışı
Proje aşağıdaki adımlarla tamamlanmıştır:

1. Veri yükleme
2. İlk veri inceleme
3. Eksik veri analizi
4. Veri temizleme
5. Hedef değişken analizi
6. Sayısal değişken analizi
7. Kategorik değişken analizi
8. Feature engineering
9. Risk skoru oluşturma
10. Risk segmentasyonu
11. Korelasyon analizi
12. İş önerileri çıkarma
13. Temiz veri ve grafik çıktılarının kaydedilmesi

---

## Veri Temizleme
Projede aşağıdaki veri ön işleme adımları uygulanmıştır:

- Sütun isimleri küçük harfe çevrilerek standartlaştırılmıştır
- Tekrar eden satırlar kontrol edilmiş ve kaldırılmıştır
- Sayısal sütunlardaki eksik değerler **median** ile doldurulmuştur
- Ödeme yöntemi kategorileri standartlaştırılmıştır:
  - `CC` → `Credit Card`
  - `COD` → `Cash on Delivery`
  - `E wallet` → `E-Wallet`

Eksik veri doldurma işleminde median kullanılmasının nedeni, mean değerine göre aykırı değerlerden daha az etkilenmesidir.

---

## Keşifsel Analiz
Hedef değişken analizi sonucunda genel churn oranı şu şekilde bulunmuştur:

- **%16.84 churn**
- **%83.16 retained**

Bu sonuç, veri setinin dengesiz olduğunu göstermektedir; ancak analiz ve segmentasyon çalışmaları için uygundur.

---

## Temel Bulgular

### 1. Tenure churn için güçlü bir sinyaldir
- Platformda kalan müşterilerin ortalama tenure değeri: **11.40**
- Churn eden müşterilerin ortalama tenure değeri: **3.86**

Bu sonuç, platformu terk eden müşterilerin çoğunlukla daha yeni müşteriler olduğunu göstermektedir. Özellikle müşteri yaşam döngüsünün erken aşamalarında retention aksiyonlarının kritik olduğu anlaşılmaktadır.

### 2. Complain davranışı churn ile güçlü şekilde ilişkilidir
- Platformda kalan müşteriler için ortalama complain değeri: **0.23**
- Churn eden müşteriler için ortalama complain değeri: **0.54**

Bu bulgu, memnuniyetsiz müşterilerin platformu terk etme ihtimalinin daha yüksek olduğunu göstermektedir.

### 3. Order count churn ile daha zayıf ilişkilidir
- Platformda kalan müşteriler için ortalama order count: **2.99**
- Churn eden müşteriler için ortalama order count: **2.81**

Arada bir fark bulunmasına rağmen bu ayrışma tenure ve complain kadar güçlü değildir.

### 4. Elle tanımlanan yüksek riskli grup çok yüksek churn göstermektedir
Özel bir yüksek risk grubu şu şekilde tanımlanmıştır:

- tenure değeri medianın altında olan müşteriler
- ve en az bir kez şikayet etmiş müşteriler

Sonuçlar:
- Yüksek riskli müşteri sayısı: **769**
- Bu grubun churn oranı: **%50.85**

Bu oran, genel churn oranı olan **%16.84**’ün oldukça üzerindedir. Bu da düşük tenure ve memnuniyetsizlik gösteren müşterilerin kritik risk grubu olduğunu göstermektedir.

---

## Feature Engineering
Projede yeni bir değişken oluşturulmuştur:

- `complaint_flag`  
  Complain değişkeni daha okunabilir bir ikili değişkene dönüştürülmüştür.

Bunun yanında aşağıdaki sinyallere dayalı olarak **kural tabanlı bir risk skoru** oluşturulmuştur:

- complain davranışı
- düşük tenure
- düşük order count
- düşük uygulama kullanımı
- düşük cashback miktarı

---

## Risk Segmentasyonu
Kural tabanlı bir risk skorlama sistemi oluşturularak müşteriler üç gruba ayrılmıştır:

- **Low Risk**
- **Medium Risk**
- **High Risk**

### Risk Skoru Mantığı
Risk skoru şu ağırlıklarla oluşturulmuştur:

- complain davranışı → +30
- düşük tenure → +20
- düşük order count → +20
- düşük app usage → +20
- düşük cashback amount → +10

### Segment Sonuçları
Segment bazında churn oranları şu şekildedir:

- **Low Risk** → **%9.58**
- **Medium Risk** → **%24.78**
- **High Risk** → **%32.27**

Bu sonuç, oluşturulan segmentasyon yapısının anlamlı olduğunu göstermektedir. Risk skoru arttıkça churn oranı da artmaktadır.

---

## Ödeme Yöntemi İçgörüsü
Kategori standardizasyonu yapıldıktan sonra ödeme yöntemlerine göre churn davranışı farklılık göstermiştir.

### Ödeme Yöntemine Göre Churn Oranları
- **Cash on Delivery** → **%24.90**
- **E-Wallet** → **%22.80**
- **UPI** → **%17.39**
- **Debit Card** → **%15.38**
- **Credit Card** → **%14.21**

Bu sonuç, **Cash on Delivery** ve **E-Wallet** kullanan müşterilerin platformu terk etme olasılığının daha yüksek olduğunu göstermektedir. **Credit Card** kullanan müşteriler ise daha stabil görünmektedir.

---

## Korelasyon Analizi
Sayısal değişkenler arasındaki ilişkileri daha iyi anlamak için korelasyon matrisi oluşturulmuştur.

Bu analiz, churn ile ilişkili olabilecek değişkenlerin birbirleriyle olan ilişkisini incelemeye yardımcı olmuş ve grup bazlı ortalama karşılaştırmalarına ek bir analitik katman sağlamıştır.

Korelasyon analizi Matplotlib kullanılarak heatmap benzeri bir matris şeklinde görselleştirilmiştir.

---

## İş Önerileri
Analiz sonuçlarına göre aşağıdaki aksiyonlar önerilmektedir:

### 1. Yeni müşteriler için onboarding süreci güçlendirilmeli
Churn eden müşterilerin tenure değerleri belirgin şekilde daha düşük olduğu için, müşterinin ilk dönem deneyimi daha yakından takip edilmeli ve iyileştirilmelidir.

### 2. Şikayet oluşturan müşterilere hızlı aksiyon alınmalı
Complain davranışı churn için en güçlü sinyallerden biridir. Şikayet eden müşterilere hızlı destek ve geri kazanım aksiyonları uygulanmalıdır.

### 3. High Risk segmentine özel retention kampanyaları tasarlanmalı
High Risk segmentindeki müşterilere proaktif teklifler, kişiselleştirilmiş kampanyalar veya sadakat odaklı teşvikler sunulmalıdır.

### 4. Ödeme yöntemine bağlı deneyim farkları incelenmeli
Cash on Delivery ve E-Wallet kullanıcılarında daha yüksek churn gözlemlenmiştir. Bu durum güven, işlem deneyimi veya kullanıcı profili farklarından kaynaklanıyor olabilir.

### 5. Düşük tenure + complain profili öncelikli segment olarak izlenmeli
Bu profil en yüksek churn yoğunluğunu göstermiştir ve aksiyon planlarında öncelikli müşteri grubu olarak ele alınmalıdır.

---

## Dahil Edilen Görselleştirmeler
Projede aşağıdaki grafikler yer almaktadır:

- churn dağılımı
- churn vs tenure
- churn vs order count
- churn vs complain
- risk segmentlerine göre churn oranı
- ödeme yöntemine göre churn oranı
- korelasyon matrisi

Tüm grafikler otomatik olarak şu klasöre kaydedilir:

`images/charts/`

---

## Üretilen Çıktılar
Proje çalıştırıldığında aşağıdaki çıktılar üretilir:

- `cleaned_ecommerce_churn.csv`
- `images/charts/` klasörü altında grafik çıktıları

---

## Proje Yapısı
```bash
ecommerce-churn-analysis/
│
├── data/
│   └── E Commerce Dataset.xlsx
├── images/
│   └── charts/
│       ├── churn_distribution.png
│       ├── churn_vs_tenure.png
│       ├── churn_vs_ordercount.png
│       ├── churn_vs_complain.png
│       ├── churn_by_risk_segment.png
│       ├── churn_by_payment_method.png
│       └── correlation_matrix.png
├── notebooks/
│   └── churn_analysis.py
├── cleaned_ecommerce_churn.csv
├── README.md
└── requirements.txt