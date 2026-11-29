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
| total_mentions   | 14661     | 5310     | 2243     | 1811     |
| mean_mentions    |   118.234 |   42.823 |   18.089 |   14.605 |
| mean_share       |     0.143 |    0.06  |    0.025 |    0.012 |
| mean_sentiment   |     0.162 |    0.165 |    0.1   |    0.062 |
| mean_return      |    -0.006 |    0.003 |   -0.009 |   -0.001 |
| std_return       |     0.169 |    0.134 |    0.067 |    0.04  |
| corr_attn_absret |     0.481 |    0.386 |    0.242 |    0.321 |
| corr_attn_abvol  |     0.224 |    0.297 |    0.2   |    0.373 |
| corr_sent_ret    |    -0.077 |   -0.055 |   -0.119 |   -0.219 |

![timeline](figures/timeline.png)

## Goal 2: who moves first

ADF test p-values (below 0.05 means the series is stationary):

|        |   GME |   AMC |    BB |   NOK |
|:-------|------:|------:|------:|------:|
| attn   | 0.17  | 0.001 | 0.007 | 0.006 |
| absret | 0.26  | 0     | 0     | 0     |
| abvol  | 0     | 0     | 0.001 | 0     |
| sent   | 0.018 | 0     | 0.026 | 0.058 |
| ret    | 0     | 0     | 0.001 | 0     |

Cross-correlations, average over the four stocks:

|   k |   mentions vs abs. return |   mentions vs abnormal volume |   sentiment vs return |
|----:|--------------------------:|------------------------------:|----------------------:|
|  -5 |                      0.37 |                          0.24 |                 -0.04 |
|  -4 |                      0.44 |                          0.27 |                 -0.05 |
|  -3 |                      0.42 |                          0.26 |                 -0.08 |
|  -2 |                      0.5  |                          0.3  |                 -0.08 |
|  -1 |                      0.59 |                          0.36 |                 -0.12 |
|   0 |                      0.36 |                          0.27 |                 -0.12 |
|   1 |                      0.35 |                          0.14 |                 -0    |
|   2 |                      0.37 |                          0.08 |                 -0.09 |
|   3 |                      0.22 |                         -0.03 |                 -0.11 |
|   4 |                      0.2  |                         -0.1  |                 -0.04 |
|   5 |                      0.11 |                         -0.18 |                 -0.13 |

![cross-correlation](figures/cross_correlation.png)

Granger tests, all days:

| ticker   | direction        | test                        |   p_lag1 |   p_lag2 |   p_lag3 |
|:---------|:-----------------|:----------------------------|---------:|---------:|---------:|
| AMC      | Reddit -> market | mentions -> abs. return     |    0.035 |    0.031 |    0.949 |
| AMC      | market -> Reddit | abs. return -> mentions     |    0     |    0.005 |    0.003 |
| AMC      | Reddit -> market | mentions -> abnormal volume |    0.114 |    0.183 |    0.128 |
| AMC      | market -> Reddit | abnormal volume -> mentions |    0.005 |    0.041 |    0.032 |
| AMC      | Reddit -> market | sentiment -> return         |    0.88  |    0.188 |    0.247 |
| AMC      | market -> Reddit | return -> sentiment         |    0.695 |    0.719 |    0.73  |
| BB       | Reddit -> market | mentions -> abs. return     |    0     |    0     |    0.022 |
| BB       | market -> Reddit | abs. return -> mentions     |    0     |    0.025 |    0.233 |
| BB       | Reddit -> market | mentions -> abnormal volume |    0.092 |    0.328 |    0.025 |
| BB       | market -> Reddit | abnormal volume -> mentions |    0.006 |    0.161 |    0.173 |
| BB       | Reddit -> market | sentiment -> return         |    0.836 |    0.529 |    0.607 |
| BB       | market -> Reddit | return -> sentiment         |    0.018 |    0.511 |    0.86  |
| GME      | Reddit -> market | mentions -> abs. return     |    0     |    0.009 |    0.012 |
| GME      | market -> Reddit | abs. return -> mentions     |    0     |    0.002 |    0.014 |
| GME      | Reddit -> market | mentions -> abnormal volume |    0.865 |    0.916 |    0.848 |
| GME      | market -> Reddit | abnormal volume -> mentions |    0.044 |    0.051 |    0.004 |
| GME      | Reddit -> market | sentiment -> return         |    0.479 |    0.281 |    0.625 |
| GME      | market -> Reddit | return -> sentiment         |    0.901 |    0.597 |    0.496 |
| NOK      | Reddit -> market | mentions -> abs. return     |    0     |    0.02  |    0.559 |
| NOK      | market -> Reddit | abs. return -> mentions     |    0     |    0.004 |    0.012 |
| NOK      | Reddit -> market | mentions -> abnormal volume |    0.785 |    0.802 |    0.41  |
| NOK      | market -> Reddit | abnormal volume -> mentions |    0.001 |    0.052 |    0.062 |
| NOK      | Reddit -> market | sentiment -> return         |    0.809 |    0.428 |    0.038 |
| NOK      | market -> Reddit | return -> sentiment         |    0.165 |    0.282 |    0.618 |

Granger tests from 16 Feb:

| ticker   | direction        | test                        |   p_lag1 |   p_lag2 |   p_lag3 |
|:---------|:-----------------|:----------------------------|---------:|---------:|---------:|
| AMC      | Reddit -> market | mentions -> abs. return     |    0.185 |    0.349 |    0.211 |
| AMC      | market -> Reddit | abs. return -> mentions     |    0.013 |    0.019 |    0.027 |
| AMC      | Reddit -> market | mentions -> abnormal volume |    0.187 |    0.387 |    0.504 |
| AMC      | market -> Reddit | abnormal volume -> mentions |    0.043 |    0.047 |    0.01  |
| AMC      | Reddit -> market | sentiment -> return         |    0.227 |    0.378 |    0.367 |
| AMC      | market -> Reddit | return -> sentiment         |    0.207 |    0.424 |    0.532 |
| BB       | Reddit -> market | mentions -> abs. return     |    0.005 |    0.002 |    0.006 |
| BB       | market -> Reddit | abs. return -> mentions     |    0.066 |    0.037 |    0.172 |
| BB       | Reddit -> market | mentions -> abnormal volume |    0.39  |    0.75  |    0.108 |
| BB       | market -> Reddit | abnormal volume -> mentions |    0.029 |    0.13  |    0.099 |
| BB       | Reddit -> market | sentiment -> return         |    0.335 |    0.551 |    0.756 |
| BB       | market -> Reddit | return -> sentiment         |    0.183 |    0.295 |    0.5   |
| GME      | Reddit -> market | mentions -> abs. return     |    0.016 |    0.021 |    0.033 |
| GME      | market -> Reddit | abs. return -> mentions     |    0.088 |    0.003 |    0.01  |
| GME      | Reddit -> market | mentions -> abnormal volume |    0.909 |    0.861 |    0.885 |
| GME      | market -> Reddit | abnormal volume -> mentions |    0.136 |    0.212 |    0.007 |
| GME      | Reddit -> market | sentiment -> return         |    0.447 |    0.836 |    0.991 |
| GME      | market -> Reddit | return -> sentiment         |    0.056 |    0.101 |    0.183 |
| NOK      | Reddit -> market | mentions -> abs. return     |    0.329 |    0.332 |    0.345 |
| NOK      | market -> Reddit | abs. return -> mentions     |    0.01  |    0.011 |    0.018 |
| NOK      | Reddit -> market | mentions -> abnormal volume |    0.276 |    0.604 |    0.424 |
| NOK      | market -> Reddit | abnormal volume -> mentions |    0.588 |    0.015 |    0.038 |
| NOK      | Reddit -> market | sentiment -> return         |    0.458 |    0.601 |    0.091 |
| NOK      | market -> Reddit | return -> sentiment         |    0.279 |    0.522 |    0.322 |

Number of stocks with p < 0.05 at lag 1:

| direction        | test                        |   tickers with p < 0.05 (all days) |   tickers with p < 0.05 (from 16 Feb) |
|:-----------------|:----------------------------|-----------------------------------:|--------------------------------------:|
| Reddit -> market | mentions -> abnormal volume |                                  0 |                                     0 |
| Reddit -> market | mentions -> abs. return     |                                  4 |                                     2 |
| Reddit -> market | sentiment -> return         |                                  0 |                                     0 |
| market -> Reddit | abnormal volume -> mentions |                                  4 |                                     2 |
| market -> Reddit | abs. return -> mentions     |                                  4 |                                     2 |
| market -> Reddit | return -> sentiment         |                                  1 |                                     0 |

![granger](figures/granger.png)

## Goal 3: prediction

Trained on 256 rows before 2021-05-01, tested on 232 rows (03 May – 13 Aug).

| predict tomorrow's   |   naive |   own history |   + other side | metric   |
|:---------------------|--------:|--------------:|---------------:|:---------|
| mentions             |   0.413 |         0.499 |          0.502 | R2       |
| abs. return          |  -0.384 |        -0.001 |         -0.061 | R2       |
| abnormal volume      |   0.506 |         0.491 |          0.503 | R2       |
| up or down           |   0.552 |         0.595 |          0.56  | accuracy |

![prediction](figures/prediction.png)
