from bs4 import BeautifulSoup
from collections import Counter
import psycopg2
import statistics


# load and parse the html file
with open("python_class_question.html", "r") as file:
    soup = BeautifulSoup(file, "html.parser")

# find, populate and save all colors (in table data col) into a list
tds = soup.find_all("td")
colors_raw_data = []

for i in range(1, len(tds), 2):
    text = tds[i].text
    colors_raw_data.extend([c.strip() for c in text.split(",")])


# count the frequency of each color in the list
color_count = Counter(colors_raw_data)
print("Colors and their counts: ", color_count)


# create a list from the frequency of each color
frequencies = list(color_count.values())
mean_freq = statistics.mean(frequencies)


# 1. mean color is the color closest to the average freq - Get frequencies - Find average - Pick closest - cross reference it to the frequency table
mean_color = min(color_count, key=lambda c: abs(color_count[c] - mean_freq))

print("1. The Mean color is: ", mean_color)


# 2. the most worn color is the color with the highest frequency
most_worn_color = color_count.most_common(1)[0]
print("2. The most worn color throughout the week is: ", most_worn_color[0], "with a frequency of: ", most_worn_color[1])



# 3. this is the middle value after sorting frequencies - convert to list - sort by frequency - pick middle index
sorted_colors = sorted(color_count.items(), key=lambda x: x[1])
middle = len(sorted_colors) // 2

median_color = sorted_colors[middle]
print("3. The Median color is: ", median_color[0], "with a frequency of: ", median_color[1])

# 4. this is the spread of data
variance = statistics.variance(frequencies, mean_freq)
print("4. The Variance is:", variance)

# 5. Probability of red is the count of red divided by the total freq of colors
total_color_freq = len(colors_raw_data)
prob_red = color_count.get("RED", 0) / total_color_freq

print("5. The Probability of a red is: ", prob_red, " OR ", prob_red*100, "%" )



# 6. to save freq list to postgresql
conn = psycopg2.connect(
    database="my_bincom_db",
    user="lord",
    password="lord127",
    host="localhost",
    port="5432"
)

cur = conn.cursor()

for color, freq in color_count.items():
    cur.execute(
        "INSERT INTO color_frequencies (color, frequency) VALUES (%s, %s)",
        (color, freq)
    )

conn.commit()
cur.close()
conn.close()
print("6. Table sucessfully saved to database")