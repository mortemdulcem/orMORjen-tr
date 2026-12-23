"""Sonuç ve Öneriler (6). Sayılar kilitli çıktılardan."""
import json, os, pandas as pd
B = os.path.dirname(os.path.abspath(__file__)) + '/'
def v(x, d=1): return f'{x:.{d}f}'.replace('.', ',').replace('-', '−')
U = pd.read_csv(B + 'tez_tek_degiskenli_48.csv').set_index('degisken'); BM = pd.read_csv(B + 'tez_cok_degiskenli_basarim.csv', index_col=0); bl, br = BM.loc['LDA'], BM.loc['LR']
H1 = pd.read_csv(B + 'tez_H1_cinsiyet_karsilastirma.csv'); H4 = pd.read_csv(B + 'tez_H4_bicim.csv').iloc[0]; YD = pd.read_csv(B + 'tez_yasgrubu_dfa.csv')
PR = pd.read_csv(B + 'tez_populasyon_karsilastirma.csv'); PT = PR[PR.uyum != 'uyumsuz']
K = [{'t': 'h', 'x': '6. SONUÇ VE ÖNERİLER', 'l': 1}, {'t': 'h', 'x': '6.1. SONUÇLAR', 'l': 2}]
mad = [
 f'Türk popülasyonunda 393 erişkinin bilgisayarlı tomografisinde orbita ölçümleri cinsiyete göre belirgin farklılık göstermiştir; {len(H1)} değişkenin {int((H1.p_BH<0.05).sum())} tanesinde cinsiyet farkı anlamlıdır.',
 f'Cinsiyetler arasındaki en büyük fark orbital hacimdedir. Tek başına en ayırt edici parametre sol orbital hacimdir (leave-one-out doğruluğu %{v(U.loc["hacimK_sol","LOO_toplam"])}); bunu sol orbital genişlik (%{v(U.loc["OW_sol","LOO_toplam"])}) ve biorbital genişlik (%{v(U.loc["BOW_ek","LOO_toplam"])}) izlemektedir.',
 f'Altı orbita parametresinden oluşan aşamalı diskriminant fonksiyonu cinsiyeti %{v(bl.dogru_LOO)}, yedi parametreli ikili lojistik regresyon modeli %{v(br.dogru_LOO)} doğrulukla tahmin etmiştir (leave-one-out çapraz doğrulama). Erkek olma olasılığı 0,95 eşiğini aşan bireylerde doğruluk %{v(bl.kesin_dogru)}’dur.',
 f'Orbita biçimi cinsiyetler arasında anlamlı olarak farklıdır; ancak farkın büyük bölümü büyüklükten kaynaklanmakta, biçim farkı medial orbita kenarında (dakriyon ve maksillofrontale) yoğunlaşmaktadır.',
 'Orbita biçiminde anlamlı yönlü asimetri bulunmakta, bireysel asimetri erkeklerde daha büyük olmaktadır.',
 f'Cinsiyet farkı 18–24, 25–44 ve 45–65 yaş gruplarının üçünde de sürmekte, cinsiyet ile yaş grubu arasında etkileşim bulunmamaktadır; fonksiyonun doğruluğu yaş gruplarında %{v(YD.dogru_top.min())}–{v(YD.dogru_top.max())} arasındadır.',
 f'Türk örneklemi diğer popülasyonlardan bildirilen değerlerden belirgin olarak farklıdır ({len(PT)} karşılaştırmanın {int((PT.q<0.05).sum())} tanesinde anlamlı fark). Başka popülasyonlarda geliştirilen kesim noktaları bu örneklemde düşük doğruluk vermiş ve sınıflamayı tek bir cinsiyete kaydırmıştır.',
 'Sonuçlar, standart kraniyometri kılavuzlarında tanımlı olmayan noktalardan türetilen ölçümler çıkarıldığında da değişmemiştir.',
]
for i, m in enumerate(mad, 1): K.append({'t': 'p', 'x': f'{i}. {m}'})
K.append({'t': 'h', 'x': '6.2. ÖNERİLER', 'l': 2})
on = [
 'Türk popülasyonunda kimliği belirlenemeyen kafatası kalıntılarında, kafatasının diğer bölgeleri bulunmadığında ya da parçalı kalıntılarda, bu çalışmada geliştirilen orbita fonksiyonu tamamlayıcı bir yöntem olarak kullanılabilir. Fonksiyonun sonucu kesin cinsiyet olarak değil, erkek olma olasılığıyla birlikte bildirilmelidir; olasılığı 0,95 ve üzerinde ya da 0,05 ve altında olan olgularda karar verilmeli, diğer olgular belirsiz olarak raporlanmalıdır.',
 'Başka popülasyonlarda geliştirilmiş orbita kesim noktaları ve fonksiyonları Türk popülasyonunda kullanılmamalıdır.',
 'Orbital hacme dayalı tahminde, bu çalışmadaki ön sınır tanımı ve segmentasyon yöntemi kullanılmalıdır; farklı yöntemlerle elde edilen hacim değerleri bu fonksiyona uygulanmamalıdır.',
 'Fonksiyonun Türkiye’nin farklı bölgelerinden ve farklı merkezlerden elde edilen bağımsız örneklemlerde sınanması, 18–24 yaş grubunda daha geniş örneklemlerle değerlendirilmesi ve orbitanın kafatasının diğer bölgeleriyle birlikte kullanıldığı modellerin geliştirilmesi önerilir.',
]
for i, m in enumerate(on, 1): K.append({'t': 'p', 'x': f'{i}. {m}'})
json.dump(K, open(B + 'sonuc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(K), 'blok')
