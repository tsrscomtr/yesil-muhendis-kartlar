# Hatırlanan Sorular Havuzu

GitHub Pages üzerinde çalışacak, mobil uyumlu soru ekleme sayfası.

## Yayın adresi
Bu proje `tsrscomtr/yesil-muhendis-kartlar` deposunda alt klasörde yayımlanır:
https://tsrscomtr.github.io/yesil-muhendis-kartlar/ksru-soru-havuzu/

## Google E-Tablolar bağlantısı
1. Google Drive'da yeni bir Google E-Tablolar dosyası oluşturun.
2. Dosyada **Uzantılar > Apps Script** yolunu izleyin.
3. Bu klasördeki `GoogleAppsScript.gs` içeriğini editöre yapıştırın ve kaydedin.
4. `setup` fonksiyonunu bir kez çalıştırın; izinleri onaylayın. `Sorular` sekmesi ve başlık satırı oluşur.
5. **Dağıt > Yeni dağıtım > Tür: Web uygulaması** seçin. Çalıştıran kullanıcı: **Ben**; erişimi olan kullanıcılar: **Herkes**. Kurum hesabınız bu erişimi engelliyorsa yöneticinizden izin gerekir.
6. Verilen `/exec` adresini kopyalayın.
7. Bu klasördeki `config.js` dosyasında boş tırnakların arasına adresi yapıştırın. Dosyayı GitHub'a kaydedin.
8. Siteyi yenileyin. Formun bilgi metni merkezi kaydın etkin olduğunu belirtir.

## Veriler
Her soru Google E-Tablolar'daki `Sorular` sekmesinde ayrı satıra eklenir. Modül, konu/tema, hatırlanan soru metni, A-E şıkları, tarih ve gönderim numarası saklanır.

## Gizlilik ve kötüye kullanım
Site adaylardan ad veya e-posta istemez. Ancak Apps Script Web App erişimi "Herkes" olarak açıldığında, bağlantıyı bilen herkes veri gönderebilir; bu nedenle tabloyu herkese açık paylaşmayın, sahip hesabıyla sınırlı tutun ve gönderimleri periyodik kontrol edin. Apps Script ve E-Tablolar kotaları geçerlidir. Bu havuz resmî sınav soru veya cevap anahtarı değildir.

GitHub Pages'in depo ayarında `main` dalı ve `/(root)` kaynak olarak seçili olmalıdır. Mevcut deponun kökünde zaten bir `.nojekyll` dosyası ve ana sayfa bulunduğundan, bu alt klasör mevcut siteye zarar vermeden ayrı URL'de yayınlanabilir.
