import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Netflix_Titles/Data/netflix_titles.csv")

#Q1: How many titles added per year?
titles_per_year = df.groupby("release_year").size() #Makes series of release_year column with # of movies per year

plt.scatter(titles_per_year.index, titles_per_year.values, s=5)
plt.xlabel("Year")
plt.ylabel("# of Movies")
plt.title("# Of Movies Per Year")
plt.show()
#Makes plt scatter plot of previous series + displays it

#Q2: Most common genres?
genre_list=[]
for genres in df['listed_in'].dropna(): #"dropna()" removes any errors/empty genres
    split_genres = genres.split(', ') #Cleans code
    genre_list.extend(split_genres) #Adds whole list to genre_list

from collections import Counter #like using dictionary to count but more efficient
genre_counts = Counter(genre_list)# sets Counter() to variable name

#Q3: Which Country produces most content?
country_list = []
for country in df['country'].dropna():
    split_countries = country.split(', ')
    country_list.extend(split_countries)

country_counts = Counter(country_list)
print(country_counts.most_common(10))
#Overall same thing as genres just don't have to import Counter again

#Q4: TV Shows vs Movies Ratio?
type_list=[]
for each in df["type"].dropna():
    type_list.append(each)
type_count = Counter(type_list) #Remember Counter = new method = new object you cant use python stuff with this object
num_movies = type_count["Movie"]
num_shows = type_count["TV Show"]
ratio = num_movies/num_shows
print(f"Ratio of TV Shows to Movies: {ratio: .1%}")

#Q5: Ratings Count Comparison
rating_list = []
for each in df["rating"].dropna():
    if "min" in each:
        continue
        #nothing
    else:
        rating_list.append(each)
rating_count = Counter(rating_list)
sorted_rating = sorted(rating_count.items(), key=lambda x: x[1], reverse=True)
labels, counts = zip(*sorted_rating)
#Remember sorted() turns counter object into list of tuples, therefore zip() isn't a counter method it's a normal python method
plt.bar(labels[:8], counts[:8])
plt.title("Top 8 Common Ratings")
plt.xticks(rotation=45)
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()
