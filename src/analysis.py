def top_genres(df):
    genres = df["listed_in"].str.split(", ", expand=True).stack()
    return genres.value_counts()

def country_analysis(df):
    countries = df["country"].str.split(", ", expand=True).stack()
    return countries.value_counts()

def yearly_trend(df):
    return df["release_year"].value_counts().sort_index()