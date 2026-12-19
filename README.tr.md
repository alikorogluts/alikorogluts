<img width="100%" src="./assets/black-sea.gif" alt="Ali Köroğlu · C# and .NET backend developer. A sailboat passes a lighthouse at sunset.">

<p align="center">
  <a href="https://alikoroglu.vercel.app"><strong>Portföy ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/alikorogluts/"><strong>LinkedIn ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/alikorogluts?tab=repositories"><strong>Depolar ↗</strong></a>
  &nbsp; · &nbsp; <a href="https://github.com/alikorogluts/alikorogluts/blob/main/README.md"><strong>English</strong></a>
</p>

Uzmanlık alanım **.NET ile backend geliştirme**. C# ve ASP.NET Core ile REST API’leri geliştiriyor, Entity Framework Core ile veri modelleri oluşturuyorum. Anlık bildirimler için SignalR, arka plan işleri için RabbitMQ kullanıyorum.

## Deneyim

- **Ziraat Teknoloji · Yazılım stajyeri** (Temmuz–Ağustos 2025) — Anlık mesajlaşma, dosya paylaşımı ve kullanıcı yönetimi için React ve TypeScript ile geliştirdiğim arayüzü .NET Web API ile entegre ettim.
- **Türkiye Halkbank · Yazılım stajyeri** (Ağustos–Eylül 2024) — Çalışanların anonim öneri gönderebildiği, ekip liderlerinin de önerileri değerlendirebildiği bir platform geliştirdim. ASP.NET Core MVC, SignalR, Entity Framework ve SQL Server kullandım.

**TEKNOFEST 2024 · Türkiye 6’ncılığı** — Altı kişilik ekibimizle drone tabanlı kaya düşmesi erken uyarı sistemi geliştirdik. Bir ekip arkadaşımla birlikte web arayüzünü, bulut iletişim panelini ve SignalR ile anlık uyarıları hazırladım.

## Seçili projeler

[![API build](https://github.com/alikorogluts/truvalens-api/actions/workflows/ci.yml/badge.svg)](https://github.com/alikorogluts/truvalens-api/actions/workflows/ci.yml) [![Worker tests](https://github.com/alikorogluts/truvalens-worker/actions/workflows/ci.yml/badge.svg)](https://github.com/alikorogluts/truvalens-worker/actions/workflows/ci.yml) [![TV tests](https://github.com/alikorogluts/salon-tv/actions/workflows/ci.yml/badge.svg)](https://github.com/alikorogluts/salon-tv/actions/workflows/ci.yml)

### [GRIT](https://www.grit.com.tr/) · Yayındaki müşteri projesi

GRİT Coğrafi Risk’in Türkçe ve İngilizce kurumsal sitesini tasarlayıp geliştirdim. Ürün kataloğunu ve haberler bölümünü ASP.NET Core MVC ve EF Core ile hazırladım. Dile göre yönlendirme, SEO ve KVKK aydınlatma sayfaları üzerinde çalıştım.

[Canlı site](https://www.grit.com.tr/) · [.NET kaynak kodu](https://github.com/alikorogluts/grit-corporate-web)

### [TruvaLens](https://github.com/alikorogluts/truvalens-api) · Yapay zekâ üretimi görsellerin tespiti

Bitirme projemde Flutter ve [Next.js](https://github.com/alikorogluts/truvalens-web) istemcilerinden görsel alan bir **.NET 9 Web API** geliştirdim. RabbitMQ analiz görevlerini [Python servisine](https://github.com/alikorogluts/truvalens-worker) iletiyor, API sonuçları PostgreSQL’e kaydediyor. İnce ayar yaptığım Swin Transformer V2 Tiny modeli **projenin test kümesinde %98,88 doğruluk** sağladı.

![API → RabbitMQ → Python](./assets/pipeline.gif)

### [Fast Chat](https://github.com/alikorogluts/fast-chat) · Gerçek zamanlı mesajlaşma

React ve TypeScript istemcisi, ASP.NET Core Web API, SignalR ve SQL Server ile hazırlanan uçtan uca mesajlaşma uygulaması. Anlık görüşmeler, dosya paylaşımı, hesap doğrulama ve moderasyon özellikleri bulunuyor.

[Canlı uygulamayı aç](https://fastchat.runasp.net) · [Kaynak kodu incele](https://github.com/alikorogluts/fast-chat)

### Diğer .NET projeleri

| Proje | Teknoloji | Kapsam |
| --- | --- | --- |
| [Attendance System](https://github.com/alikorogluts/attendance-system) | ASP.NET Core 6/9, Flutter, EF Core, SQL Server | Akademik yoklama, ders kaydı, raporlama ve parola sıfırlama (arşiv projesi) |
| [Cafe Management Web](https://github.com/alikorogluts/cafe-management-web) | ASP.NET Core MVC 6, ADO.NET, SQL Server | Ürün, tarif maliyeti ve kafe yönetimi |
| [Cafe Management Desktop](https://github.com/alikorogluts/cafe-management-desktop) | C#, Windows Forms, .NET Framework 4.7.2 | Masaüstü stok ve tarif yönetimi |
| [MiniStock](https://github.com/alikorogluts/mini-stock) | ASP.NET MVC 5, EF6, SQL Server | Stok ve sipariş yönetimi |
| [Weather Dashboard](https://github.com/alikorogluts/weather-dashboard) | ASP.NET Core 9, React, TypeScript, Selenium | React ve MVC arayüzlerini birleştiren ortak hava durumu servisi |

### [Salon TV](https://github.com/alikorogluts/salon-tv) · Samsung TV için kumanda

Televizyonum açıldığında yaklaşık 30 saniye boyunca yavaş çalışıyordu. Tizen için bir ana ekran ve yerel ağ üzerinden WebSocket ile doğrudan TV’ye komut gönderen bir telefon kumandası geliştirdim.

<details>
<summary>Salon TV kapağını ve portföy ekran görüntüsünü göster</summary>

[![Salon TV](./assets/salon.svg)](https://github.com/alikorogluts/salon-tv)

[![Portfolio & CMS](https://raw.githubusercontent.com/alikorogluts/portfolio-alikoroglu/main/docs/screenshots/public-portfolio.png)](https://github.com/alikorogluts/portfolio-alikoroglu)

</details>

### [Portfolio & CMS](https://github.com/alikorogluts/portfolio-alikoroglu)

Next.js ile geliştirdiğim yönetim panelinden projelerimi yayımlıyor ve görselleri yönetiyorum. PostgreSQL sorguları için Prisma kullanıyorum.

## Kullandığım teknolojiler

<p>
  <img src="./assets/icons/csharp.svg" width="36" height="36" alt="C#" title="C#"> &nbsp;
  <img src="./assets/icons/dotnetcore.svg" width="36" height="36" alt=".NET" title=".NET"> &nbsp;
  <img src="./assets/icons/postgresql.svg" width="36" height="36" alt="PostgreSQL" title="PostgreSQL"> &nbsp;
  <img src="./assets/icons/rabbitmq.svg" width="36" height="36" alt="RabbitMQ" title="RabbitMQ"> &nbsp;
  <img src="./assets/icons/docker.svg" width="36" height="36" alt="Docker" title="Docker"> &nbsp;
  <img src="./assets/icons/python.svg" width="36" height="36" alt="Python" title="Python"> &nbsp;
  <img src="./assets/icons/typescript.svg" width="36" height="36" alt="TypeScript" title="TypeScript"> &nbsp;
  <img src="./assets/icons/react.svg" width="36" height="36" alt="React" title="React"> &nbsp;
  <img src="./assets/icons/flutter.svg" width="36" height="36" alt="Flutter" title="Flutter">
</p>

## GitHub etkinliği

![Arşivler dahil, fork ve profil depoları hariç ana dile göre açık projeler](./assets/stats-tr.svg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/alikorogluts/alikorogluts/main/assets/activity-dark.svg">
  <img width="100%" alt="A coral snake follows my GitHub contributions over the past year." src="./assets/activity.svg">
</picture>
