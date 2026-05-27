from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# =========================
# SETUP FOLDER
# =========================

BASE_DIR = Path(__file__).parent
SCREENSHOT_DIR = BASE_DIR / "screenshot"

SCREENSHOT_DIR.mkdir(exist_ok=True)


def membership_degrees(variable, value):
    degrees = {}
    for term_name, term in variable.terms.items():
        degrees[term_name] = fuzz.interp_membership(
            variable.universe,
            term.mf,
            value,
        )
    return degrees


def plot_variable(ax, variable, value, title, value_label):
    for term_name, term in variable.terms.items():
        ax.plot(variable.universe, term.mf, label=term_name)

    ax.axvline(value, color='black', linestyle='--', linewidth=1.5, label=value_label)
    ax.set_title(title)
    ax.set_xlabel(variable.label)
    ax.set_ylabel('Membership')
    ax.set_ylim(0, 1.05)
    ax.grid(alpha=0.3)
    ax.legend()


def get_category(score):
    if score >= 60:
        return "PRIORITAS TINGGI"
    if score >= 40:
        return "PRIORITAS SEDANG"
    return "PRIORITAS RENDAH"


def normalize_income(value):
    return min(max(int(value), 0), 300000)


def normalize_family(value):
    return min(max(int(value), 0), 10)


def evaluate_fuzzy_result(income_input, family_input):
    normalized_income = normalize_income(income_input)
    normalized_family = normalize_family(family_input)
    simulation = ctrl.ControlSystemSimulation(priority_ctrl)
    simulation.input['income'] = normalized_income
    simulation.input['family'] = normalized_family
    simulation.compute()

    hasil = simulation.output['priority']
    income_degrees = membership_degrees(income, normalized_income)
    family_degrees = membership_degrees(family, normalized_family)
    priority_degrees = membership_degrees(priority, hasil)

    rule_strengths = {
        'rule1_low_large_to_high': min(income_degrees['low'], family_degrees['large']),
        'rule2_low_medium_to_high': min(income_degrees['low'], family_degrees['medium']),
        'rule2b_low_small_to_medium': min(income_degrees['low'], family_degrees['small']),
        'rule3_medium_medium_to_medium': min(income_degrees['medium'], family_degrees['medium']),
        'rule3b_medium_small_to_low': min(income_degrees['medium'], family_degrees['small']),
        'rule3c_medium_large_to_high': min(income_degrees['medium'], family_degrees['large']),
        'rule4_high_to_low': income_degrees['high'],
    }

    dominant_income = max(income_degrees, key=income_degrees.get)
    dominant_family = max(family_degrees, key=family_degrees.get)
    dominant_priority = max(priority_degrees, key=priority_degrees.get)
    kategori = get_category(hasil)

    return {
        'income': income_input,
        'family': family_input,
        'normalized_income': normalized_income,
        'normalized_family': normalized_family,
        'priority': hasil,
        'category': kategori,
        'income_degrees': income_degrees,
        'family_degrees': family_degrees,
        'priority_degrees': priority_degrees,
        'rule_strengths': rule_strengths,
        'dominant_income': dominant_income,
        'dominant_family': dominant_family,
        'dominant_priority': dominant_priority,
    }


def save_fuzzy_result(case_name, income_input, family_input):
    result = evaluate_fuzzy_result(income_input, family_input)
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_case_name = case_name.replace(' ', '_').replace('/', '_')

    log_file = SCREENSHOT_DIR / f"hasil_{safe_case_name}_{now}.txt"
    graph_file = SCREENSHOT_DIR / f"grafik_{safe_case_name}_{now}.png"

    print("\n" + "=" * 50)
    print(f"HASIL PERHITUNGAN FUZZY: {case_name}")
    print("=" * 50)
    print(f"Income              : {result['income']}")
    print(f"Jumlah Keluarga     : {result['family']}")
    print(f"Income Normalisasi  : {result['normalized_income']}")
    print(f"Keluarga Normalisasi: {result['normalized_family']}")
    print(f"Nilai Prioritas     : {round(result['priority'], 2)}")
    print(f"Kategori            : {result['category']}")
    print("\nMETRIK FUZZY")
    print("-" * 50)
    print(f"Derajat Income      : {result['income_degrees']}")
    print(f"Derajat Family      : {result['family_degrees']}")
    print(f"Kekuatan Rule       : {result['rule_strengths']}")
    print(f"Derajat Output      : {result['priority_degrees']}")
    print(f"Label Dominan Input : income={result['dominant_income']}, family={result['dominant_family']}")
    print(f"Label Dominan Output: {result['dominant_priority']}")

    with open(log_file, "w", encoding="utf-8") as f:
        f.write(f"HASIL PERHITUNGAN FUZZY: {case_name}\n")
        f.write("=" * 50 + "\n")
        f.write(f"Income              : {result['income']}\n")
        f.write(f"Jumlah Keluarga     : {result['family']}\n")
        f.write(f"Income Normalisasi  : {result['normalized_income']}\n")
        f.write(f"Keluarga Normalisasi: {result['normalized_family']}\n")
        f.write(f"Nilai Prioritas     : {round(result['priority'], 2)}\n")
        f.write(f"Kategori            : {result['category']}\n")
        f.write("\nMETRIK FUZZY\n")
        f.write("-" * 50 + "\n")
        f.write("Derajat keanggotaan income:\n")
        for term_name, degree in result['income_degrees'].items():
            f.write(f"- {term_name:<10}: {degree:.4f}\n")

        f.write("Derajat keanggotaan family:\n")
        for term_name, degree in result['family_degrees'].items():
            f.write(f"- {term_name:<10}: {degree:.4f}\n")

        f.write("Kekuatan aktivasi rule:\n")
        for rule_name, degree in result['rule_strengths'].items():
            f.write(f"- {rule_name:<30}: {degree:.4f}\n")

        f.write("Derajat keanggotaan output priority:\n")
        for term_name, degree in result['priority_degrees'].items():
            f.write(f"- {term_name:<10}: {degree:.4f}\n")

        f.write(f"Label dominan income            : {result['dominant_income']}\n")
        f.write(f"Label dominan family            : {result['dominant_family']}\n")
        f.write(f"Label dominan output priority   : {result['dominant_priority']}\n")
        f.write("\nCatatan:\n")
        f.write("- Pada fuzzy, metrik yang umum untuk satu proses inferensi adalah derajat keanggotaan, kekuatan rule, dan hasil defuzzifikasi.\n")
        f.write("- Metrik seperti akurasi, precision, recall, dan F1 baru relevan jika tersedia data label ground truth untuk evaluasi banyak sampel.\n")

    fig, axes = plt.subplots(3, 1, figsize=(12, 14))
    plot_variable(axes[0], income, result['normalized_income'], 'Grafik Membership Income', f"input={result['normalized_income']}")
    plot_variable(axes[1], family, result['normalized_family'], 'Grafik Membership Family', f"input={result['normalized_family']}")
    plot_variable(axes[2], priority, result['priority'], 'Grafik Membership Priority', f"hasil={result['priority']:.2f}")
    fig.suptitle(f'Visualisasi Hasil Fuzzy: {case_name}', fontsize=16)
    fig.tight_layout(rect=(0, 0, 1, 0.98))
    fig.savefig(graph_file, dpi=200)
    plt.close(fig)

    print("\nHasil berhasil disimpan ke:")
    print(log_file)
    print(graph_file)

    return {
        'case_name': case_name,
        'income': result['income'],
        'family': result['family'],
        'priority': result['priority'],
        'category': result['category'],
        'log_file': log_file,
        'graph_file': graph_file,
    }


def save_dataset_overview(dataset_results):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    summary_df = pd.DataFrame(dataset_results)
    summary_file = SCREENSHOT_DIR / f"ringkasan_dataset_{timestamp}.csv"
    log_file = SCREENSHOT_DIR / f"hasil_dataset_semua_{timestamp}.txt"
    graph_file = SCREENSHOT_DIR / f"grafik_dataset_semua_{timestamp}.png"

    summary_df.to_csv(summary_file, index=False)

    category_counts = summary_df['category'].value_counts().reindex(
        ['PRIORITAS RENDAH', 'PRIORITAS SEDANG', 'PRIORITAS TINGGI'],
        fill_value=0,
    )

    with open(log_file, "w", encoding="utf-8") as f:
        f.write("RINGKASAN HASIL FUZZY SELURUH DATASET\n")
        f.write("=" * 50 + "\n")
        f.write(f"Total Data                 : {len(summary_df)}\n")
        f.write(f"Rata-rata Prioritas        : {summary_df['priority'].mean():.2f}\n")
        f.write(f"Prioritas Minimum          : {summary_df['priority'].min():.2f}\n")
        f.write(f"Prioritas Maksimum         : {summary_df['priority'].max():.2f}\n")
        f.write(f"Rata-rata Income           : {summary_df['income'].mean():.2f}\n")
        f.write(f"Rata-rata Jumlah Keluarga  : {summary_df['family'].mean():.2f}\n")
        f.write("\nDistribusi Kategori:\n")
        for category, count in category_counts.items():
            f.write(f"- {category:<18}: {count}\n")

    colors = {
        'PRIORITAS RENDAH': '#d95f02',
        'PRIORITAS SEDANG': '#7570b3',
        'PRIORITAS TINGGI': '#1b9e77',
    }
    point_colors = summary_df['category'].map(colors)

    fig, axes = plt.subplots(2, 2, figsize=(16, 10))

    axes[0, 0].scatter(summary_df['normalized_income'], summary_df['priority'], c=point_colors, s=12, alpha=0.5)
    axes[0, 0].set_title('Income vs Priority')
    axes[0, 0].set_xlabel('Income Normalisasi')
    axes[0, 0].set_ylabel('Nilai Prioritas')
    axes[0, 0].grid(alpha=0.3)

    family_priority = summary_df.groupby('family')['priority'].mean().sort_index()
    axes[0, 1].plot(family_priority.index, family_priority.values, marker='o', color='#1f77b4')
    axes[0, 1].set_title('Rata-rata Priority per Jumlah Keluarga')
    axes[0, 1].set_xlabel('Jumlah Keluarga')
    axes[0, 1].set_ylabel('Rata-rata Prioritas')
    axes[0, 1].grid(alpha=0.3)

    axes[1, 0].bar(category_counts.index, category_counts.values, color=[colors[label] for label in category_counts.index])
    axes[1, 0].set_title('Distribusi Kategori Prioritas')
    axes[1, 0].set_xlabel('Kategori')
    axes[1, 0].set_ylabel('Jumlah Data')
    axes[1, 0].tick_params(axis='x', rotation=10)

    axes[1, 1].hist(summary_df['priority'], bins=20, color='#4c78a8', edgecolor='white')
    axes[1, 1].set_title('Distribusi Nilai Priority')
    axes[1, 1].set_xlabel('Nilai Prioritas')
    axes[1, 1].set_ylabel('Frekuensi')
    axes[1, 1].grid(alpha=0.3)

    fig.suptitle('Ringkasan Fuzzy Seluruh Dataset', fontsize=16)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(graph_file, dpi=200)
    plt.close(fig)

    print("\nRingkasan dataset berhasil disimpan ke:")
    print(summary_file)
    print(log_file)
    print(graph_file)

# =========================
# LOAD DATASET
# =========================

data_file = BASE_DIR / "data.csv"
data = pd.read_csv(data_file, sep=';')

print("=" * 50)
print("DATASET")
print("=" * 50)
print(data.head())

# =========================
# FUZZY VARIABLES
# =========================

income = ctrl.Antecedent(np.arange(0, 300001, 1), 'income')
family = ctrl.Antecedent(np.arange(0, 11, 1), 'family')

priority = ctrl.Consequent(np.arange(0, 101, 1), 'priority')

# =========================
# MEMBERSHIP FUNCTION
# =========================

income['low'] = fuzz.trimf(income.universe, [0, 0, 80000])
income['medium'] = fuzz.trimf(income.universe, [50000, 120000, 200000])
income['high'] = fuzz.trimf(income.universe, [150000, 300000, 300000])

family['small'] = fuzz.trimf(family.universe, [0, 0, 3])
family['medium'] = fuzz.trimf(family.universe, [2, 4, 6])
family['large'] = fuzz.trimf(family.universe, [5, 10, 10])

priority['low'] = fuzz.trimf(priority.universe, [0, 0, 40])
priority['medium'] = fuzz.trimf(priority.universe, [30, 50, 70])
priority['high'] = fuzz.trimf(priority.universe, [60, 100, 100])

# =========================
# RULES
# =========================

rule1 = ctrl.Rule(income['low'] & family['large'], priority['high'])

rule2 = ctrl.Rule(income['low'] & family['medium'], priority['high'])

rule2b = ctrl.Rule(income['low'] & family['small'], priority['medium'])

rule3 = ctrl.Rule(income['medium'] & family['medium'], priority['medium'])

rule3b = ctrl.Rule(income['medium'] & family['small'], priority['low'])

rule3c = ctrl.Rule(income['medium'] & family['large'], priority['high'])

rule4 = ctrl.Rule(income['high'], priority['low'])

# =========================
# CONTROL SYSTEM
# =========================

priority_ctrl = ctrl.ControlSystem([
    rule1,
    rule2,
    rule2b,
    rule3,
    rule3b,
    rule3c,
    rule4
])

print("\n" + "=" * 50)
print("PILIH SUMBER DATA")
print("=" * 50)
print("1. Input manual")
print("2. Ambil 1 baris dari dataset")
print("3. Generate semua baris dataset")

mode = input("Pilih mode (1/2/3): ").strip()

if mode == '1':
    print("\n" + "=" * 50)
    print("INPUT DATA MASYARAKAT")
    print("=" * 50)
    income_input = int(input("Masukkan Total Income : "))
    family_input = int(input("Masukkan Jumlah Anggota Keluarga : "))
    save_fuzzy_result('manual', income_input, family_input)
elif mode == '2':
    print("\n" + "=" * 50)
    print("PILIH BARIS DATASET")
    print("=" * 50)
    print(data.head(10))
    row_number = int(input("Masukkan nomor baris dataset: "))
    selected_row = data.iloc[row_number]
    save_fuzzy_result(
        f'dataset_row_{row_number}',
        int(selected_row['Total_income']),
        int(selected_row['Family_mem']),
    )
elif mode == '3':
    print("\nMemproses seluruh dataset...")
    summary_rows = []
    for row_number, row in data.iterrows():
        result = evaluate_fuzzy_result(
            int(row['Total_income']),
            int(row['Family_mem']),
        )
        summary_rows.append({
            'row': row_number,
            'income': result['income'],
            'family': result['family'],
            'normalized_income': result['normalized_income'],
            'normalized_family': result['normalized_family'],
            'priority': round(result['priority'], 2),
            'category': result['category'],
            'dominant_income': result['dominant_income'],
            'dominant_family': result['dominant_family'],
            'dominant_priority': result['dominant_priority'],
        })

    save_dataset_overview(summary_rows)
else:
    print("Mode tidak valid. Jalankan ulang program dan pilih 1, 2, atau 3.")