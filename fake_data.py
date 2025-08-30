import pandas as pd
from faker import Faker

fake=Faker()
profiles= [fake.profile() for _ in range(10)]

df= pd.DataFrame(profiles)
df = df[['name','mail','address']]

number= [fake.phone_number() for _ in range(0,10)]
comment =''

df['Phone number'] = number
df['Comment'] = comment

df.rename(columns={'name':'Name','address':'Address'}, inplace=True)
df.to_csv('fake_data.csv',index=False)