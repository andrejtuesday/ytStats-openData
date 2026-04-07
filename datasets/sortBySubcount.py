import pandas

channel = pandas.read_csv("Originals/df_channels.tsv", sep = "\t")
# category_cc	join_date	channel	name_cc	subscribers_cc	videos_cc	subscriber_rank_sb

channelcount = 1024

# .columns from pandas = zoz dataset[x, y, z ...]
channelCollumn = channel.columns[4]


# nlargest = take the biggest one from the collumns inside 
topChannels = channel.nlargest(channelcount, channelCollumn)

topChannels.to_csv("channels.tsv", sep="\t", index=False)


# Load the timeseries data
timeseries = pandas.read_csv("Originals/df_timeseries.tsv", sep="\t")

# Filter timeseries to include only top channels
top_channel_ids = topChannels["channel"].tolist()
top_timeseries = timeseries[timeseries["channel"].isin(top_channel_ids)]

top_timeseries.to_csv("timeseries.tsv", sep="\t", index=False)
