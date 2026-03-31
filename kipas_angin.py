import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu      = ctrl.Antecedent(np.arange(0, 41, 1),  'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan  = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan')

suhu['Dingin'] = fuzz.trimf(suhu.universe, [0,  0, 15])
suhu['Sejuk']  = fuzz.trimf(suhu.universe, [10, 20, 28])
suhu['Hangat'] = fuzz.trimf(suhu.universe, [22, 30, 36])
suhu['Panas']  = fuzz.trimf(suhu.universe, [30, 40, 40])

kelembapan['Rendah'] = fuzz.trimf(kelembapan.universe, [0,  0,  40])
kelembapan['Sedang'] = fuzz.trimf(kelembapan.universe, [25, 50, 75])
kelembapan['Tinggi'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

kecepatan['Mati']    = fuzz.trimf(kecepatan.universe, [0,   0,  20])
kecepatan['Pelan']   = fuzz.trimf(kecepatan.universe, [10,  25, 40])
kecepatan['Sedang']  = fuzz.trimf(kecepatan.universe, [30,  50, 70])
kecepatan['Cepat']   = fuzz.trimf(kecepatan.universe, [60,  75, 90])
kecepatan['Maksimal']= fuzz.trimf(kecepatan.universe, [80, 100, 100])

aturan1  = ctrl.Rule(suhu['Dingin'],
                     kecepatan['Mati'])

aturan2  = ctrl.Rule(suhu['Sejuk']  & kelembapan['Rendah'],
                     kecepatan['Pelan'])

aturan3  = ctrl.Rule(suhu['Sejuk']  & kelembapan['Sedang'],
                     kecepatan['Pelan'])

aturan4  = ctrl.Rule(suhu['Sejuk']  & kelembapan['Tinggi'],
                     kecepatan['Sedang'])

aturan5  = ctrl.Rule(suhu['Hangat'] & kelembapan['Rendah'],
                     kecepatan['Sedang'])

aturan6  = ctrl.Rule(suhu['Hangat'] & kelembapan['Sedang'],
                     kecepatan['Cepat'])

aturan7  = ctrl.Rule(suhu['Hangat'] & kelembapan['Tinggi'],
                     kecepatan['Cepat'])

aturan8  = ctrl.Rule(suhu['Panas']  & kelembapan['Rendah'],
                     kecepatan['Cepat'])

aturan9  = ctrl.Rule(suhu['Panas']  & kelembapan['Sedang'],
                     kecepatan['Maksimal'])

aturan10 = ctrl.Rule(suhu['Panas']  & kelembapan['Tinggi'],
                     kecepatan['Maksimal'])

engine = ctrl.ControlSystem([
    aturan1, aturan2, aturan3, aturan4, aturan5,
    aturan6, aturan7, aturan8, aturan9, aturan10
])
system = ctrl.ControlSystemSimulation(engine)

test_cases = [
    (10, 30,  "Dingin + Kelembapan Rendah  -> diharapkan: Mati/Pelan"),
    (22, 55,  "Sejuk  + Kelembapan Sedang  -> diharapkan: Pelan/Sedang"),
    (30, 70,  "Hangat + Kelembapan Tinggi  -> diharapkan: Cepat"),
    (38, 85,  "Panas  + Kelembapan Tinggi  -> diharapkan: Maksimal"),
    (25, 40,  "Hangat + Kelembapan Rendah  -> diharapkan: Sedang"),
]

print("=" * 65)
print(f"{'Suhu':>6} {'Kelembapan':>12} {'Kecepatan Kipas':>18}   Keterangan")
print("=" * 65)
for suhu_val, kel_val, keterangan in test_cases:
    system.input['suhu']       = suhu_val
    system.input['kelembapan'] = kel_val
    system.compute()
    hasil = system.output['kecepatan']
    print(f"{suhu_val:>5}C  {kel_val:>10}%  {hasil:>16.2f}   {keterangan}")
print("=" * 65)

suhu.view()
kelembapan.view()
kecepatan.view(sim=system)
input("\nTekan ENTER untuk keluar...")