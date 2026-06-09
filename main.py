import pandas as pd
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()

df = pd.DataFrame(data)

df = df[['id', 'name', 'email']]

df.to_csv("result.csv", index=False)

print("Done!")
