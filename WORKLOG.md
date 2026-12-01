# The Scissors — Çalışma Günlüğü

Bu dosya, proje üzerinde yapılan çalışmaların ve önemli kararların kısa, izlenebilir kaydıdır. Her görev sonunda güncellenir.

## Proje

- Motor: Unreal Engine 5.8.x
- Proje: `SurvivorsTemplate.uproject`
- Çalışma dizini: `C:\\Users\\Niyazi\\-the-scissors`
- Ana konu: Survivor tarzı oynanış, BabyDoll karakteri ve Scissor Snip başlangıç/level-up yeteneği.

## Bilinen önemli asset'ler

- Karakter: `Content/SurvivorsTemplate/Blueprints/Character/BP_BabyDoll.uasset`
- Temel karakter: `Content/SurvivorsTemplate/Blueprints/Character/BP_Base_Character.uasset`
- Yetenek sistemi: `Content/SurvivorsTemplate/Blueprints/Character/BP_Abilities_Component.uasset`
- Save Game: `Content/SurvivorsTemplate/Blueprints/Saves/BP_SG_Player.uasset`
- Karakter tablosu: `Content/SurvivorsTemplate/Blueprints/DataTables/DT_AvailableCharacters.uasset`
- Yetenek tablosu: `Content/SurvivorsTemplate/Blueprints/DataTables/DT_ActiveAbilities.uasset`

## Scissor Snip durumu

- Scissor Snip level-up seçimlerinde görünür durumda.
- `DT_ActiveAbilities` içinde `ScissorSnip1`–`ScissorSnip5` satırları mevcut.
- `integrate_scissor_snip_levelup.py`, Scissor Snip kartlarını ve level-up bağlantısını eklemek için kullanılmıştır.
- Daha önce `DT_AvailableCharacters/Char1` başlangıç yeteneği `Scissor Snip` yapılınca mevcut başlangıç sistemi bozuldu.
- Bu değişiklik geri alındı; `Char1` tekrar `Hammer` değerine getirildi ve Unreal Output Log üzerinden kayıt doğrulandı.
- Scissor Snip'i başlangıç yeteneği yapmak için yalnızca DataTable satırını değiştirmek yeterli değildir. Blueprint başlangıç yeteneği akışı, save data ve `EvolutionTracker` başlatma mantığı birlikte incelenmelidir.

## Son görülen uyarılar

- `BP_Abilities_Component` içinde boş `EvolutionTracker` dizisine indeksle erişim uyarıları görüldü.
- Bazı PIE oturumlarında `CallFunc_ComponentOverlapActors_OutActors_1` dizisi boşken 0. elemana erişim uyarısı görüldü.
- `EOS_Auth_InvalidToken` ve RecastNavMesh uyarıları da görüldü; bunlar Scissor Snip değişikliğinden bağımsız olabilir.

## Mevcut değişiklikler

Önceden kullanıcı tarafından yapılmış olabilecek değişiklikler korunmalıdır. Git durumunda daha önce görülen dosyalar:

- `BP_BabyDoll.uasset`
- `BP_Base_Character.uasset`
- `BP_SG_Player.uasset`
- `DT_AvailableCharacters.uasset`

Bu dosyalar kullanıcı açıkça istemedikçe `git restore`, `git checkout` veya benzeri yıkıcı işlemlerle geri alınmamalıdır.

## Kullanılan yardımcı script'ler

- `tools/create_scissor_snip.py`
- `tools/attach_scissor_snip.py`
- `tools/integrate_scissor_snip_levelup.py`
- `tools/create_abp_babydoll.py`

## Skill kullanım kuralları

Skill dosyaları Codex'in çalışma talimatlarıdır; bu Markdown dosyası onları otomatik olarak yüklemez. Her görevde yalnızca ilgili skill'in güncel `SKILL.md` dosyası okunur.

- Unreal Blueprint işi: `unreal-blueprints`
- Unreal Editor üzerinden canlı asset/Blueprint değişikliği: `unreal-engine-skills-for-codex:unreal-mcp`
- Enhanced Input: `unreal-enhanced-input`
- Niagara/VFX: `unreal-niagara`
- Ses: `ue-audio-system`
- Material/rendering: `ue-materials-rendering`
- Oynanış geri bildirimi: `game-feel`
- Performans: `performance-optimization`
- Paketleme: `unreal-packaging`

Skill'ler baştan topluca yüklenmez; görev kapsamına göre seçilir ve talimatları o görev başlamadan okunur.

## Çalışma ilkeleri

- Unreal binary asset'leri doğrudan metin olarak düzenlenmez.
- Önce mevcut kullanıcı değişiklikleri ve Git durumu kontrol edilir.
- İlgisiz asset'lere dokunulmaz.
- Blueprint değişikliğinden sonra compile/save ve mümkünse PIE doğrulaması yapılır.
- Doğrulanmayan sonuç kesinleşmiş gibi yazılmaz.
- Her önemli işlem bu dosyaya tarihli bir kayıt olarak eklenir.

## Güncel kayıtlar

### 2026-11-30 - Slot event-driven mimari teşhisi

- Kullanıcı isteği doğrultusunda slot sistemi için `docs/slot_system_event_driven.md` oluşturuldu.
- Mevcut prototip incelendi: `Spin` gerçek Function değil custom event olarak duruyor.
- Fiziksel actor tarafında `ReceiveTick` kullanıldığı teyit edildi.
- `SpinFromSystem` custom event çağrısının function çağrısı gibi kullanılması güvenilir kabul edilmedi.
- Refactor hedefi: `BPI_SlotMachine` + dispatcher + Timeline/TimelineComponent; `Event Tick` ve `Cast To` tamamen kaldırılacak.

### 2026-11-29 - Sonraki iş: makası tutuyormuş gibi locomotion

- Kullanıcı Animation Sequence/Sequencer düzenlemesini tamamladı.
- Eksik kalan sonraki görev: karakterin makası elinde tutuyormuş gibi görünmesi için locomotion/taşıma animasyonu eklemek.
- Bu görev sonraki aşamaya bırakıldı; mevcut makas animasyonu tamamlanmış kabul ediliyor.

### 2026-11-29 - Scissor Blockout geniş açılı animasyon aktarımı

- Blender `Scissor_Blockout.blend` içindeki aç/kapa action'ının orta key açısı genişletildi: sol/sağ kanatlar yaklaşık `±0.80 rad` (toplam yaklaşık 92°), frame 1-10, 24 FPS.
- Makara/pulley objeleri export dışında bırakıldı; makas parçaları skeletal FBX'e aktarıldı.
- Güncel FBX: `Content/Art/Scissors/Scissor_OpenClose_Blender.fbx`.
- Unreal yeniden import komutu hazır: `tools/import_scissor_blockout_ue.py` (materials ve textures açık).
- Unreal mesh importu tamamlandı ve kaydedildi. Animasyon ayrı import edilerek `/Game/Art/Scissors/SK_Scissor_Blockout_Blender_Anim` asset'i güncellendi; log'da import edilen yol doğrulandı. Bu işlem Animation Sequence üzerinde elle yapılacak additive key yerine kaynak FBX'i güncellediği için kalıcıdır.

### 2026-11-26 — Çalışma günlüğü yeniden oluşturuldu

- Discard sonrası `WORKLOG.md` yeniden oluşturuldu.
- Scissor Snip başlangıç denemesinin geri alındığı ve mevcut teknik durum kaydedildi.
- Sonraki adım: başlangıç yeteneği Blueprint akışını inceleyerek Scissor Snip desteğini sistemi bozmadan tasarlamak.

### 2026-11-26 — Save verisi sonrası Scissor Snip tekrar denendi

- Save verisinin eski başlangıç yeteneğini tekrar yazdığı varsayımıyla `DT_AvailableCharacters/Char1` yeniden `Scissor Snip` yapıldı.
- Asset Unreal Editor Python konsolu üzerinden kaydedildi; PIE başlatıldı ve oturum çalıştı.
- Test sonrasında geçici script silindi. Başlangıç silahının oyun içindeki görünümü henüz kesin olarak doğrulanmış sayılmıyor; gerekirse save akışı ve runtime oyuncu yetenekleri ayrı izlenecek.


### 2026-11-26 - Gercek baslangic kaynagi duzeltildi

- `BP_Base_Character` Class Default Object icindeki `StartingAbility` alaninin dogrudan `E_ActiveAbilities.HAMMER` oldugu tespit edildi.
- Alan `E_ActiveAbilities.SCISSOR_SNIP` yapildi; Blueprint compile edildi ve asset kalici olarak kaydedildi.
- PIE oturumu baslatilip durduruldu. `EvolutionTracker` bos dizi uyarilari ayri bir hata olarak devam ediyor.

### 2026-11-26 - Scissor Snip baslangic yetenegi tamamlandi

- Kök neden bulundu: `BP_Abilities_Component > SetStartingAbility` içindeki `Switch on E_ActiveAbilities` düğümünün `Scissor Snip` çıkışı boştu.
- `Level Up Scissor Snip` çağrısı eklendi ve Scissor dalına bağlandı.
- `BP_Abilities_Component` başarıyla compile edildi; PIE testinde Scissor Snip çalıştı.

### 2026-11-28 - Karakterin SKM_Quinn_Simple'a donmesinin kaynagi

- Akis: `LoadLastCharacterClass` -> `BFL_Helper.LoadPlayerData` -> save slot yoksa yeni save olusturup `SaveData.Character`'i `DT_AvailableCharacters/Char1` satirindan dolduruyor -> `S_SetCharacterData` -> OnRep mesh'i degistiriyor.
- `Saved/SaveGames` bos, yani her PIE'de Char1 kullaniliyor. Char1 `Character SK` alanini hic override etmemis; `ST_AvailableCharacters` struct varsayilani `SKM_Quinn_Simple` oldugu icin Quinn geliyor. Diger satirlar (Char2-4) SKM_Manny kullaniyor.
- Duzeltme scripti: `tools/fix_default_character_babydoll.py` (editor Python konsolunda calisir, Char1 -> SKM_BabyDoll, Saved/Backups'a yedek alir). Henuz calistirilip PIE ile dogrulanmadi.

### 2026-11-28 - M_Arena dusmanlarin takilmasi: CrowdManager MaxAgents

- Belirti: bazi dusmanlar yerinde durup idle animasyonu oynatiyor. Teshis scriptleri: `tools/ue/diagnose_enemy_stuck.py`, `tools/ue/watch_stuck_enemies.py`.
- Bulgu: takilanlar hep 50. dusmandan sonra spawn olanlar (index 50+), PathFollowing=MOVING, gecerli yol var ama hiz 0. `BP_Base_AIController` = DetourCrowdAIController; UCrowdManager varsayilan MaxAgents=50, kalabaliga giremeyen ajan hic hiz almiyor.
- Duzeltme: `Config/DefaultEngine.ini` -> `[/Script/AIModule.CrowdManager] MaxAgents=300`. Editor yeniden baslatildi, PIE ile dogrulandi (kullanici: duzeldi).
## 2026-11-30 - Event-driven slot refactor

- `BPI_SlotMachine` oluşturuldu (`RequestSpin`, `CanSpin`).
- `BP_SlotSystemComponent` içine gerçek `RequestSpin` Function graph eklendi; üç hedef 0–3 aralığında rastgele üretiliyor.
- Unreal 5.8 Python binding’inde mevcut Blueprint’e interface uygulama API’si bulunamadı; actor tarafı editor üzerinden uygulanacak.
- `Event Tick` ve eski fiziksel spin prototipi henüz kaldırılmadı; Timeline sürücüsü bağlanmadan kaldırılmayacak.

## 2026-11-30 - Spin dönüşü onarımı

- Kök neden bulundu: üç `SetRelativeRotation` node’u kopuktu; reel pivotlarına hiçbir dönüş uygulanmıyordu.
- `Event Tick` kaldırıldı.
- `SpinTimerStep` + non-looping `SetTimerByEvent` ile Tick’siz event-driven animasyon kuruldu.
- Başlangıç hedefleri BeginPlay’de üretiliyor; her callback `SpinElapsed` ve X ekseni `Roll` rotasyonunu güncelliyor.
- Değişiklikler henüz commit edilmedi; `git status` içinde `BP_BabyDoll.uasset` ve `BP_PhysicalSlotActor.uasset` modified olarak duruyor.

## Yapılacaklar (açık işler)

- **Sonuç bilgisi / kazanma gösterimi eksik**: son commit mesajı ("slot eklendi ama sonuç bilgisi ve tam oturmuyor gibi hissettiriyor") bunu doğruluyor. Spin bittiğinde reel sonuçlarının karşılaştırılıp oyuncuya bildirilmesi (win/lose, ödül) henüz tamamlanmadı veya güvenilir değil. Sonuç üretimi ile görsel animasyon ayrı tutulmalı (AGENTS.md kuralı).
- **Timeline sürücüsü bağlanmadı**: `docs/slot_system_event_driven.md` planındaki `Timeline`/`TimelineComponent` tabanlı easing/yavaşlama hâlâ eklenmedi; şu an doğrusal `SpinTimerStep` callback'leri ile dönüyor.
- **`BPI_SlotMachine` interface'i actor tarafına henüz uygulanmadı**: Python binding'de uygulama API'si bulunamadığı için editor üzerinden elle yapılması gerekiyor (`BP_PhysicalSlotActor` / ilgili slot actor'lar).
- **Eski fiziksel spin prototipi tamamen temizlenmedi**: Event Tick kaldırıldı ama eski prototipe ait kalıntı node/değişkenlerin olup olmadığı tekrar kontrol edilmeli.
- **BP_PhysicalSlotActor / BP_SlotSystemComponent arasında tekrar eden mantık** olup olmadığı gözden geçirilmeli (AGENTS.md: paylaşılan konfigürasyon tek yerde tutulmalı).
- **Runtime doğrulama bekliyor**: spin rotasyon fix'i ve sonuç akışı PIE üzerinde henüz gözlemlenerek doğrulanmadı; "çalışıyor" iddiası şu an için kesinleşmiş değil.
