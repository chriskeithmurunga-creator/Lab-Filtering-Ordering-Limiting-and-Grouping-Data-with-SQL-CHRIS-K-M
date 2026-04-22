import pandas as pd
import sqlite3

# ──────────────────────────────────────────────
# PART I & II: Planets DB — Filtering
# ──────────────────────────────────────────────
conn1 = sqlite3.connect('planets.db')

# Preview
print("=== All Planets ===")
print(pd.read_sql("SELECT * FROM planets;", conn1))

# Step 1 – Planets with 0 moons
df_no_moons = pd.read_sql("""
    SELECT * FROM planets
    WHERE num_of_moons = 0;
""", conn1)
print("\n=== Step 1: Planets with 0 moons ===")
print(df_no_moons)

# Step 2 – Name and mass of planets with exactly 7-letter names
df_name_seven = pd.read_sql("""
    SELECT name, mass FROM planets
    WHERE LENGTH(name) = 7;
""", conn1)
print("\n=== Step 2: Planets with 7-letter names ===")
print(df_name_seven)

# Step 3 – Name and mass for planets with mass <= 1.00
df_mass = pd.read_sql("""
    SELECT name, mass FROM planets
    WHERE mass <= 1.00;
""", conn1)
print("\n=== Step 3: Planets with mass <= 1.00 ===")
print(df_mass)

# Step 4 – Planets with at least 1 moon and mass < 1.00
df_mass_moon = pd.read_sql("""
    SELECT * FROM planets
    WHERE num_of_moons >= 1
    AND mass < 1.00;
""", conn1)
print("\n=== Step 4: Planets with >= 1 moon and mass < 1.00 ===")
print(df_mass_moon)

# Step 5 – Name and color of planets with 'blue' in their color
df_blue = pd.read_sql("""
    SELECT name, color FROM planets
    WHERE color LIKE '%blue%';
""", conn1)
print("\n=== Step 5: Planets with 'blue' in color ===")
print(df_blue)

# ──────────────────────────────────────────────
# PART III: Dogs DB — Ordering and Limiting
# ──────────────────────────────────────────────
conn2 = sqlite3.connect('dogs.db')

print("\n=== All Dogs ===")
print(pd.read_sql("SELECT * FROM dogs;", conn2))

# Step 6 – Hungry dogs sorted youngest to oldest
df_hungry = pd.read_sql("""
    SELECT name, age, breed FROM dogs
    WHERE hungry = 1
    ORDER BY age ASC;
""", conn2)
print("\n=== Step 6: Hungry dogs (youngest to oldest) ===")
print(df_hungry)

# Step 7 – Hungry dogs aged 2–7, sorted alphabetically
df_hungry_ages = pd.read_sql("""
    SELECT name, age, hungry FROM dogs
    WHERE hungry = 1
    AND age BETWEEN 2 AND 7
    ORDER BY name ASC;
""", conn2)
print("\n=== Step 7: Hungry dogs aged 2–7 (alphabetical) ===")
print(df_hungry_ages)

# Step 8 – 4 oldest dogs, sorted by breed alphabetically
df_4_oldest = pd.read_sql("""
    SELECT name, age, breed FROM dogs
    ORDER BY age DESC
    LIMIT 4;
""", conn2)
df_4_oldest = df_4_oldest.sort_values('breed').reset_index(drop=True)
print("\n=== Step 8: 4 oldest dogs (sorted by breed) ===")
print(df_4_oldest)

# ──────────────────────────────────────────────
# PART IV & V: Babe Ruth DB — Aggregation & Grouping
# ──────────────────────────────────────────────
conn3 = sqlite3.connect('babe_ruth.db')

print("\n=== All Babe Ruth Stats ===")
print(pd.read_sql("SELECT * FROM babe_ruth_stats;", conn3))

# Step 9 – Total years played
df_ruth_years = pd.read_sql("""
    SELECT COUNT(year) AS total_years
    FROM babe_ruth_stats;
""", conn3)
print("\n=== Step 9: Total years played ===")
print(df_ruth_years)

# Step 10 – Total career home runs
df_hr_total = pd.read_sql("""
    SELECT SUM(HR) AS total_home_runs
    FROM babe_ruth_stats;
""", conn3)
print("\n=== Step 10: Total career home runs ===")
print(df_hr_total)

# Step 11 – Years played per team
df_teams_years = pd.read_sql("""
    SELECT team, COUNT(year) AS number_years
    FROM babe_ruth_stats
    GROUP BY team;
""", conn3)
print("\n=== Step 11: Years per team ===")
print(df_teams_years)

# Step 12 – Teams where avg at-bats > 200
df_at_bats = pd.read_sql("""
    SELECT team, AVG(at_bats) AS average_at_bats
    FROM babe_ruth_stats
    GROUP BY team
    HAVING AVG(at_bats) > 200;
""", conn3)
print("\n=== Step 12: Teams with avg at-bats > 200 ===")
print(df_at_bats)

# ──────────────────────────────────────────────
# Close connections
# ──────────────────────────────────────────────
conn1.close()
conn2.close()
conn3.close()
