
#Visualizations
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Publications by year
# Example data for papers_by_year
import pandas as pd
papers_by_year = pd.Series(data=[10, 15, 20, 25], index=[2018, 2019, 2020, 2021])
plt.bar(papers_by_year.index, papers_by_year.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

# Top journals
# Example data for top_journals
top_journals = pd.Series(data=[30, 20, 15], index=["Journal A", "Journal B", "Journal C"])
top_journals.plot(kind='bar', title="Top Publishing Journals")
plt.show()

# Word cloud of titles
# Example data for all_titles
all_titles = "Example title one Example title two Example title three"

wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off') 
plt.show()