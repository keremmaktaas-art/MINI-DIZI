# Kayıp Mektup — Mini Dizi

- Tür: Dram ve aksiyon
- Görsel tarz: Gerçekçi, sinematik
- Bölüm süresi: 60 saniye
- Sezon: 10 bölüm
- Video formatı: 1080x1920, 9:16 MP4

## Ücretsiz otomasyon

- Senaryo ve sahne planı: `episodes/episode-01.json`
- Üretim paketi: GitHub Actions ile hazırlanır.
- MP4 montajı: FFmpeg ile GitHub Actions üzerinde yapılır.
- Ücretli video üretim API'si kullanılmaz.

## Bölüm 1 MP4 oluşturma

1. `assets/episode-01/` klasörüne `scene-01.jpg` ... `scene-06.jpg` adlarıyla altı adet 9:16 sahne görseli ekle.
2. GitHub deposunda **Actions** sekmesine gir.
3. **Render episode 1 video** iş akışını seç ve **Run workflow** düğmesine bas.
4. İşlem başarılı olunca `kayip-mektup-episode-01-mp4` artifact'ini indir.

## Ücretsiz plan sınırları

GitHub Actions'ın ücretsiz dakika ve depolama kotaları geçerlidir. Bu yöntem sabit görselleri yavaş kamera hareketleriyle MP4'e dönüştürür; kendi başına yeni AI video sahneleri üretmez. Tam hareketli, fotogerçekçi AI video için ayrı bir üretim servisi gerekir.

## Karakter referansı

Aile görselini sahne görsellerini üretirken referans olarak kullan. Aynı yüzleri, yaşları, saçları ve kıyafet paletini koru.
