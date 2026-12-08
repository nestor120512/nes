# Figura 1 del resumen de LES de inicio temprano (n = 12), redibujada en español con coma decimal.
import sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT = sys.argv[1]
grupos = [
 ('Sociodemográficas', [('Sexo femenino', 11)]),
 ('Mucocutáneas', [('Eritema malar', 2)]),
 ('Musculoesqueléticas', [('Artralgia', 8), ('Artritis', 1)]),
 ('Sistémicas', [('Trastorno renal', 5), ('Proteinuria', 4), ('Leucopenia', 3), ('Anemia hemolítica', 1), ('Serositis', 1), ('Trombocitopenia', 1), ('Trastorno neurológico', 1)]),
 ('Perfil inmunológico', [('ANA positivos', 8), ('Anti-ADN de doble cadena positivo', 6), ('C3 bajo', 6), ('C4 bajo', 6), ('Anti-RNP positivo', 4)]),
 ('Actividad (SLEDAI-2K)', [('Leve (1-5 puntos)', 3), ('Moderada (6-10 puntos)', 3), ('Alta (11-19 puntos)', 1), ('Muy alta (≥20 puntos)', 1)]),
]
rows = []
for g, items in grupos:
    rows.append(('H', g, None))
    rows += [('I', n, v) for n, v in items]
fig, ax = plt.subplots(figsize=(7.2, 8.2), dpi=300)
NAVY, TEAL, GRAY = '#1F3D7A', '#2E9C8A', '#E6E9EE'
y = 0; ticks = []; labels = []
for kind, name, v in rows:
    if kind == 'H':
        ax.text(-0.02, y, name.upper(), transform=ax.get_yaxis_transform(), ha='right', va='center', fontsize=8.5, fontweight='bold', color=NAVY)
    else:
        ax.barh(y, 100, color=GRAY, height=0.62, zorder=1)
        ax.barh(y, v / 12 * 100, color=TEAL, height=0.62, zorder=2)
        ax.text(101.5, y, f'{v}/12 ({v/12*100:.1f} %)'.replace('.', ','), va='center', fontsize=8, color='#222222')
        ticks.append(y); labels.append(name)
    y -= 1
ax.set_yticks(ticks); ax.set_yticklabels(labels, fontsize=8.2)
ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(['0 %', '25 %', '50 %', '75 %', '100 %'], fontsize=8)
ax.tick_params(axis='y', length=0)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.grid(axis='x', color='white', linewidth=1.2, zorder=3)
ax.set_ylim(y + 0.4, 0.6)
plt.tight_layout(); plt.subplots_adjust(right=0.80)
plt.savefig(OUT, dpi=300, facecolor='white'); print('ok', OUT)
