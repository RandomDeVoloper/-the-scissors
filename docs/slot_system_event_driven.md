# Slot System — Event-Driven Blueprint Architecture

## Zorunlu kurallar

- `Event Tick` kullanılmayacak.
- `Cast To ...` kullanılmayacak.
- Blueprint'ler birbirine doğrudan cast ile bağlanmayacak.
- Haberleşme için yalnızca Blueprint Interface, Event Dispatcher ve açık component referansları kullanılacak.
- Sürekli animasyon için Tick yerine Timeline/TimelineComponent kullanılacak.
- Sonuç üretimi ile görsel reel animasyonu ayrı sorumluluklar olacak.
- Random sonuç animasyon sırasında değil, spin başlamadan önce üretilecek.
- Her reel kendi hedef sembolünü ve hedef açısını taşıyacak.

## Sorumluluklar

### `BP_SlotSystemComponent`

Slot makinesinin kurallarını taşır:

- Reel sayısı: `3`
- Sembol sayısı: `4`
- Sembol açısı: `90°`
- Rastgele hedef sembol üretimi
- Ekstra dönüş sayısı
- Spin state: `Idle`, `Spinning`, `Completed`
- `OnSpinRequested`
- `OnSpinStarted`
- `OnReelTargetReady(ReelIndex, SymbolIndex, TargetAngle)`
- `OnReelStopped(ReelIndex, SymbolIndex)`
- `OnSpinCompleted`

Bu component fiziksel pivotları veya meshleri bilmez.

### `BP_PhysicalSlotActor`

Fiziksel görünümü yönetir:

- `ReelPivot_1`
- `ReelPivot_2`
- `ReelPivot_3`
- Her pivot için Timeline/TimelineComponent
- `OnReelTargetReady` dispatcher’ına bind olur
- Gelen hedef açıyı ilgili Timeline’a verir
- Timeline update sırasında ilgili pivotun X ekseni `Roll` değerini günceller
- Timeline finished olduğunda `OnReelStopped` çağrılır

Bu actor random sayı üretmez ve slot kuralı hesaplamaz.

### `BPI_SlotMachine`

Dış sistemlerin fiziksel actor sınıfını bilmeden spin başlatması için:

```text
RequestSpin()
CanSpin() -> bool
```

Karakter, interaction sistemi veya makas bu interface mesajını kullanır.

## Doğru akış

```text
Interaction / Character
        |
        v
BPI_SlotMachine.RequestSpin
        |
        v
BP_PhysicalSlotActor
        |
        v
BP_SlotSystemComponent.GenerateSpinResult
        |
        +--> OnSpinStarted
        |
        +--> OnReelTargetReady(0)
        +--> OnReelTargetReady(1)
        +--> OnReelTargetReady(2)
                    |
                    v
              Reel Timelines
                    |
                    v
              OnReelStopped
                    |
                    v
              OnSpinCompleted
```

## Mevcut durum / teşhis

2026-11-30 itibarıyla:

- `BPI_SlotMachine` asset’i oluşturuldu; `RequestSpin` ve `CanSpin` sözleşmeleri hazır.
- `BP_SlotSystemComponent` içine gerçek `RequestSpin` Blueprint Function eklendi; üç reel için 0–3 arası hedef sembol üretir.
- `BP_PhysicalSlotActor` henüz interface’i Python API ile otomatik uygulamış değil; Unreal 5.8 Python binding’i `add_implemented_interface` ve `implemented_interfaces` özelliğini sunmuyor. Bu adım editor tarafında uygulanacak.
- `BP_PhysicalSlotActor` içindeki `ReceiveTick` kaldırıldı.
- Fiziksel sürücü `SpinTimerStep` custom event + non-looping `SetTimerByEvent` zincirine geçirildi.
- Üç `SetRelativeRotation` düğümü yeniden bağlandı; hedef açı `TargetAngle * Alpha`, eksen `MakeRotator.Roll`.
- Eski `Spin`/`SpinFromSystem` custom event prototipleri debug artığıdır; gerçek çağrı noktası `RequestSpin` Function olmalı.

## Refactor sırası

1. `Spin` custom event kaldırılacak.
2. `GenerateSpinResult` gerçek Blueprint Function yapılacak.
3. `BPI_SlotMachine` oluşturulacak.
4. `OnReelTargetReady` dispatcher parametreleri eklenecek.
5. Fiziksel actor’de `ReceiveTick` kaldırıldı.
6. Timer callback sürücüsü ile reel pivotları X ekseninde güncelleniyor.
7. İleride Timer yerine Timeline/TimelineComponent takılabilir; bu değişim artık mimari olarak izole.
8. Her reel finished event’i dispatcher’a aktarılacak.
9. Üç reel tamamlanınca `OnSpinCompleted` çağrılacak.
10. BeginPlay otomatik test kapatılacak; tetikleme interface üzerinden yapılacak.

## Kabul kriterleri

- Blueprint graph’larında `Event Tick` bulunmayacak.
- Slot sistemi içinde `Cast To` node’u bulunmayacak.
- `Spin` sonucu tek çağrıda üretilecek.
- Aynı spin sırasında hedef semboller değişmeyecek.
- Reel’ler Tick kullanmadan X ekseninde dönecek.
- Reel’ler farklı sürelerde durabilecek.
- Son reel durduktan sonra yalnızca bir kez `OnSpinCompleted` yayınlanacak.
- Sistem level Blueprint’e bağımlı olmayacak.
