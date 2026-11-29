# WSB vs. Wall Street: results

53,186 posts, 124 trading days with Reddit data (28 Jan – 16 Aug 2021).

## Sentiment check on the annotated comments

| method     |   accuracy |   macro_f1 |   auc_bull_vs_bear |
|:-----------|-----------:|-----------:|-------------------:|
| vader      |      0.371 |      0.321 |              0.533 |
| vader_wsb  |      0.434 |      0.355 |              0.632 |
| classifier |      0.658 |      0.546 |              0.803 |

## Goal 1: daily measures

|                  |       GME |      AMC |       BB |      NOK |
|:-----------------|----------:|---------:|---------:|---------:|
| days             |   124     |  124     |  124     |  124     |
| total_mentions   | 14661     | 5310     | 2334     | 1925     |
| mean_mentions    |   118.234 |   42.823 |   18.823 |   15.524 |
| mean_share       |     0.143 |    0.06  |    0.026 |    0.012 |
| mean_sentiment   |     0.162 |    0.165 |    0.106 |    0.065 |
| mean_return      |    -0.006 |    0.003 |   -0.009 |   -0.001 |
| std_return       |     0.169 |    0.134 |    0.067 |    0.04  |
| corr_attn_absret |     0.481 |    0.386 |    0.247 |    0.323 |
| corr_attn_abvol  |     0.224 |    0.297 |    0.205 |    0.374 |
| corr_sent_ret    |    -0.077 |   -0.055 |   -0.144 |   -0.23  |

![timeline](figures/timeline.png)

## Goal 2: who moves first

ADF test p-values (below 0.05 means the series is stationary):

|        |   GME |   AMC |    BB |   NOK |
|:-------|------:|------:|------:|------:|
| attn   | 0.17  | 0.001 | 0.006 | 0.006 |
| absret | 0.26  | 0     | 0     | 0     |
| abvol  | 0     | 0     | 0.001 | 0     |
| sent   | 0.018 | 0     | 0.009 | 0.031 |
| ret    | 0     | 0     | 0.001 | 0     |

Cross-correlations, average over the four stocks:

|   k |   mentions vs abs. return |   mentions vs abnormal volume |   sentiment vs return |
|----:|--------------------------:|------------------------------:|----------------------:|
|  -5 |                      0.37 |                          0.24 |                 -0.03 |
|  -4 |                      0.44 |                          0.27 |                 -0.04 |
|  -3 |                      0.42 |                          0.26 |                 -0.08 |
|  -2 |                      0.5  |                          0.3  |                 -0.09 |
|  -1 |                      0.59 |                          0.36 |                 -0.12 |
|   0 |                      0.36 |                          0.27 |                 -0.13 |
|   1 |                      0.35 |                          0.14 |                  0    |
|   2 |                      0.37 |                          0.08 |                 -0.1  |
|   3 |                      0.22 |                         -0.03 |                 -0.12 |
|   4 |                      0.21 |                         -0.1  |                 -0.05 |
|   5 |                      0.12 |                         -0.17 |                 -0.13 |

![cross-correlation](figures/cross_correlation.png)

Granger tests, all days:

| ticker   | direction        | test                        |   p_lag1 |   p_lag2 |   p_lag3 |
|:---------|:-----------------|:----------------------------|---------:|---------:|---------:|
| AMC      | Reddit -> market | mentions -> abs. return     |    0.043 |    0.042 |    0.807 |
| AMC      | market -> Reddit | abs. return -> mentions     |    0     |    0.002 |    0.001 |
| AMC      | Reddit -> market | mentions -> abnormal volume |    0.073 |    0.096 |    0.068 |
| AMC      | market -> Reddit | abnormal volume -> mentions |    0.003 |    0.017 |    0.007 |
| AMC      | Reddit -> market | sentiment -> return         |    0.772 |    0.237 |    0.412 |
| AMC      | market -> Reddit | return -> sentiment         |    0.779 |    0.577 |    0.506 |
| BB       | Reddit -> market | mentions -> abs. return     |    0.001 |    0     |    0.059 |
| BB       | market -> Reddit | abs. return -> mentions     |    0     |    0.058 |    0.372 |
| BB       | Reddit -> market | mentions -> abnormal volume |    0.091 |    0.23  |    0.083 |
| BB       | market -> Reddit | abnormal volume -> mentions |    0.009 |    0.394 |    0.323 |
| BB       | Reddit -> market | sentiment -> return         |    0.317 |    0.499 |    0.186 |
| BB       | market -> Reddit | return -> sentiment         |    0.026 |    0.62  |    0.805 |
| GME      | Reddit -> market | mentions -> abs. return     |    0     |    0.009 |    0.01  |
| GME      | market -> Reddit | abs. return -> mentions     |    0     |    0.003 |    0.014 |
| GME      | Reddit -> market | mentions -> abnormal volume |    0.904 |    0.999 |    0.677 |
| GME      | market -> Reddit | abnormal volume -> mentions |    0.046 |    0.029 |    0     |
| GME      | Reddit -> market | sentiment -> return         |    0.332 |    0.236 |    0.536 |
| GME      | market -> Reddit | return -> sentiment         |    0.944 |    0.616 |    0.375 |
| NOK      | Reddit -> market | mentions -> abs. return     |    0     |    0.023 |    0.572 |
| NOK      | market -> Reddit | abs. return -> mentions     |    0     |    0.003 |    0.006 |
| NOK      | Reddit -> market | mentions -> abnormal volume |    0.863 |    0.739 |    0.405 |
| NOK      | market -> Reddit | abnormal volume -> mentions |    0.001 |    0.075 |    0.096 |
| NOK      | Reddit -> market | sentiment -> return         |    0.652 |    0.201 |    0.009 |
| NOK      | market -> Reddit | return -> sentiment         |    0.311 |    0.088 |    0.172 |

Granger tests from 16 Feb:

| ticker   | direction        | test                        |   p_lag1 |   p_lag2 |   p_lag3 |
|:---------|:-----------------|:----------------------------|---------:|---------:|---------:|
| AMC      | Reddit -> market | mentions -> abs. return     |    0.107 |    0.234 |    0.601 |
| AMC      | market -> Reddit | abs. return -> mentions     |    0.003 |    0.007 |    0.004 |
| AMC      | Reddit -> market | mentions -> abnormal volume |    0.219 |    0.466 |    0.583 |
| AMC      | market -> Reddit | abnormal volume -> mentions |    0.028 |    0.017 |    0.001 |
| AMC      | Reddit -> market | sentiment -> return         |    0.23  |    0.353 |    0.572 |
| AMC      | market -> Reddit | return -> sentiment         |    0.133 |    0.275 |    0.334 |
| BB       | Reddit -> market | mentions -> abs. return     |    0.013 |    0.012 |    0.02  |
| BB       | market -> Reddit | abs. return -> mentions     |    0.081 |    0.128 |    0.371 |
| BB       | Reddit -> market | mentions -> abnormal volume |    0.659 |    0.925 |    0.307 |
| BB       | market -> Reddit | abnormal volume -> mentions |    0.082 |    0.276 |    0.128 |
| BB       | Reddit -> market | sentiment -> return         |    0.159 |    0.396 |    0.34  |
| BB       | market -> Reddit | return -> sentiment         |    0.25  |    0.596 |    0.649 |
| GME      | Reddit -> market | mentions -> abs. return     |    0.013 |    0.017 |    0.038 |
| GME      | market -> Reddit | abs. return -> mentions     |    0.072 |    0.006 |    0.008 |
| GME      | Reddit -> market | mentions -> abnormal volume |    0.865 |    0.715 |    0.817 |
| GME      | market -> Reddit | abnormal volume -> mentions |    0.143 |    0.162 |    0     |
| GME      | Reddit -> market | sentiment -> return         |    0.685 |    0.907 |    0.966 |
| GME      | market -> Reddit | return -> sentiment         |    0.07  |    0.087 |    0.12  |
| NOK      | Reddit -> market | mentions -> abs. return     |    0.228 |    0.268 |    0.344 |
| NOK      | market -> Reddit | abs. return -> mentions     |    0.006 |    0.009 |    0.009 |
| NOK      | Reddit -> market | mentions -> abnormal volume |    0.426 |    0.759 |    0.618 |
| NOK      | market -> Reddit | abnormal volume -> mentions |    0.554 |    0.026 |    0.068 |
| NOK      | Reddit -> market | sentiment -> return         |    0.632 |    0.404 |    0.039 |
| NOK      | market -> Reddit | return -> sentiment         |    0.135 |    0.149 |    0.069 |

Number of stocks with p < 0.05 at lag 1:

| direction        | test                        |   tickers with p < 0.05 (all days) |   tickers with p < 0.05 (from 16 Feb) |
|:-----------------|:----------------------------|-----------------------------------:|--------------------------------------:|
| Reddit -> market | mentions -> abnormal volume |                                  0 |                                     0 |
| Reddit -> market | mentions -> abs. return     |                                  4 |                                     2 |
| Reddit -> market | sentiment -> return         |                                  0 |                                     0 |
| market -> Reddit | abnormal volume -> mentions |                                  4 |                                     1 |
| market -> Reddit | abs. return -> mentions     |                                  4 |                                     2 |
| market -> Reddit | return -> sentiment         |                                  1 |                                     0 |

![granger](figures/granger.png)

### Robustness: day-to-day changes

GME mentions and GME absolute return both fade from January to August, so the ADF test can't confirm they are stationary, and two series sharing a trend can look related through the trend alone. Repeating the mention / abs. return tests on day-to-day changes (today minus yesterday) removes that trend.

ADF p-values of the changes:

|        |   GME |   AMC |   BB |   NOK |
|:-------|------:|------:|-----:|------:|
| attn   |     0 |     0 |    0 |     0 |
| absret |     0 |     0 |    0 |     0 |

Number of stocks with p < 0.05 at lag 1, using changes:

| direction        | test                        |   tickers with p < 0.05 (all days) |   tickers with p < 0.05 (from 16 Feb) |
|:-----------------|:----------------------------|-----------------------------------:|--------------------------------------:|
| Reddit -> market | mentions -> abnormal volume |                                  0 |                                     0 |
| Reddit -> market | mentions -> abs. return     |                                  1 |                                     0 |
| Reddit -> market | sentiment -> return         |                                  0 |                                     0 |
| market -> Reddit | abnormal volume -> mentions |                                  0 |                                     1 |
| market -> Reddit | abs. return -> mentions     |                                  1 |                                     1 |
| market -> Reddit | return -> sentiment         |                                  1 |                                     0 |

## Goal 3: prediction

Trained on 256 rows before 2021-05-01, tested on 208 rows (06 May – 13 Aug).

| predict tomorrow's   |   naive |   own history |   + other side | metric   |
|:---------------------|--------:|--------------:|---------------:|:---------|
| mentions             |   0.39  |         0.467 |          0.479 | R2       |
| abs. return          |  -0.366 |         0.009 |         -0.101 | R2       |
| abnormal volume      |   0.559 |         0.522 |          0.523 | R2       |
| up or down           |   0.543 |         0.582 |          0.572 | accuracy |

![prediction](figures/prediction.png)
