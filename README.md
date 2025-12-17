# CPU Scheduling Simulator

## Proje Yapısı
- `simulator.py`: Ana simülasyon mantığı.
- `process_data.py`: Process sınıfı ve dosya okuma işlemleri.
- `processes.txt`: Örnek girdi dosyası.

## Kurulum ve Çalıştırma
Proje Python 3 gerektirir.

Veri yükleme testi için:
```bash
python -c "from process_data import load_processes; print(load_processes('processes.txt'))"
```
