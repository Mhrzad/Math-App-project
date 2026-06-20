import pandas as pd
import matplotlib.pyplot as plt

FILE_PATH = "D:/پروژه 3.xlsx"
df = pd.read_excel(FILE_PATH, header=0)
df.columns = ['DataSize', 'Alg1', 'Alg2', 'Alg3']

new_row = {'DataSize': '700KB', 'Alg1': 80, 'Alg2': 320, 'Alg3': 700}

if not ((df['DataSize'] == '700KB') & (df['Alg1'] == 80)).any():
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_excel(FILE_PATH, index=False)
    print("new row added")
else:
    print("row already exists")

df['Size_KB'] = df['DataSize'].str.extract('(\d+)').astype(int)


fig, axes = plt.subplots(1, 3, figsize=(18, 5))

df.plot.bar(x='Size_KB', y=['Alg1', 'Alg2', 'Alg3'], ax=axes[0], legend=True)
axes[0].set_title('Bar Chart')
axes[0].set_xlabel('Data Size (KB)')
axes[0].set_ylabel('Run Time')

df.plot.line(x='Size_KB', y=['Alg1', 'Alg2', 'Alg3'], ax=axes[1], marker='o')
axes[1].set_title('Line Chart')
axes[1].set_xlabel('Data Size (KB)')
axes[1].set_ylabel('Run Time')

df[['Alg1', 'Alg2', 'Alg3']].plot.box(ax=axes[2])
axes[2].set_title('Box Plot')
axes[2].set_ylabel('Run Time')

plt.tight_layout()
plt.show()


avg_alg2 = df['Alg2'].mean()
print(f"Average: {avg_alg2}")