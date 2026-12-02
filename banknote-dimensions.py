import pandas as pd
import matplotlib.pyplot as plt

dimensions = pd.read_csv('banknote-dimensions.csv')
print(dimensions.head(20))
Longest_banknote = dimensions['length'].max()
print(Longest_banknote)
Shortest_banknote = dimensions['length'].min()
print(Shortest_banknote)
avg_banknote = dimensions['length'].mean()
print(avg_banknote)
Longest_notes = dimensions.query('length > 142').sort_values(by = 'length', ascending = False)
Shortest_notes = dimensions.query('length < 143').sort_values(by = 'length', ascending = False)
print(Longest_notes.head(20))
print(Shortest_notes.head(20))
dimensions['max'] = Longest_notes['length']
dimensions['min'] = Shortest_notes['length']
#print(dimensions.shape[0])
length = dimensions.groupby('currency').agg(max = ('length', 'max'), min = ('length', 'min')).reset_index().sort_values(by = 'min', ascending = True)
#print(length.head(20))
plt.scatter(length['min'], length['max'], alpha = 0.5)
points = [110, 130, 150]
for point in points:
    plt.axvline(x = point,color = 'green', alpha = 0.5, linestyle = '--')
for i in range(len(length)):
    plt.annotate(
        'Czech Koruna(Has the maximum length on average)',
        (140, 170),
        xytext = (-15, 5),
        textcoords = 'offset points',
        fontsize = 8,
        arrowprops = dict(arrowstyle = '->')
    )
plt.xlabel('Shortest Banknotes')
plt.ylabel('Longest Banknotes')
plt.title('Comparison of banknotes by length')
plt.axis('equal')
plt.show()
width = dimensions.groupby('currency').agg(max = ('width', 'max'), min = ('width', 'min')).reset_index().sort_values(by = 'min', ascending = False)
print(width.head(20))
plt.scatter(width['min'], width['max'], alpha = 0.5)
vlines = [60, 65, 70]
for vline in vlines:
    plt.axvline(x = vline,color = 'green', alpha = 0.5, linestyle = '--')
plt.xlabel('Thinnest Banknotes')
plt.ylabel('Widest Banknotes')
plt.title('Comparison of banknotes by width')
plt.axis('equal')
plt.show()
currency_groups = dimensions.groupby('currency').agg(unique_lengths = ('length', 'nunique'), unique_widths = ('width', 'nunique'))
only_length_consistent = ((currency_groups['unique_lengths'] == 1) & (currency_groups['unique_widths'] > 1))
only_width_consistent = ((currency_groups['unique_lengths'] > 1) & (currency_groups['unique_widths'] == 1))
length_and_width_vary = ((currency_groups['unique_lengths'] > 1) & (currency_groups['unique_widths'] > 1))
length_and_width_consistent = ((currency_groups['unique_lengths'] == 1) & (currency_groups['unique_widths'] == 1))
total_currencies = len(currency_groups)
percentage_length_consistent = only_length_consistent/total_currencies*100
percentage_width_consistent = only_width_consistent/total_currencies*100
percentage_both_vary = length_and_width_vary/total_currencies*100
percentage_none_vary = length_and_width_consistent/total_currencies*100
print("Currencies with consistent length;")
print(only_length_consistent.value_counts())
print("\nCurrencies with consistent width;")
print(only_width_consistent.value_counts())
print("\nCurrencies with varying length and width;")
print(length_and_width_vary.value_counts())
print("\nCurrencies with consistent length and width;")
print(length_and_width_consistent.value_counts())
print("\nPercentage of currencies with consistent length;")
print(percentage_length_consistent.sum())
print("\nPercentage of currencies with consistent width;")
print(percentage_width_consistent.sum())
print("\nPercentage of currencies with varying length and width;")
print(percentage_both_vary.sum())
print("\nPercentage of currencies with consistent length and width;")
print(percentage_none_vary.sum())
categories = ['Only length is consistent', 'Only width is consistent', 'Both vary', 'None vary'] 
percentages = [0, 33.3, 45.2, 21.4]
plt.pie(percentages, labels = categories, autopct = "%1.1f%%", startangle = 90, explode = (0.1, 0, 0, 0))
plt.legend(categories, title = "Categories", loc = "lower right")
plt.title("Currency Dimension Consistency")
plt.show()