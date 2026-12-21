# define S&P500 ticker
s&p500 = yf.Ticker("^GSPC")

# Download 10yo data
df_s&p500 = s&p500.history(period="10y", auto_adjust=true)

# Keep only the close column
df_s&p500 = df_s&p500[["Close"]].copy()

# Create the dialy return column
df_s&p500["Return"] = df_s&p500["Close"].pct_change()

# Delete the first nule value
df_s&p500 = df_s&p500.dropna()

# Show the first rows
df_s&p500.head()
