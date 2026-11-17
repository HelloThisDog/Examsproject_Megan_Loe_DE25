import pandas as pd
import duckdb as db

#reading the raw data
df = pd.read_csv("data/Binding_of_Isaac_stats.csv", sep=";")

#starting the transformations, by coping and pasting from the EDA
snake_case_df = df.rename({'cause of loss': 'cause_of_loss', #makes the column names snake case
                           'Ending goal': 'ending_goal', 
                           'boss rush': 'boss_rush',
                           'Hush beaten': 'hush_beaten',
                           'Delirium beaten': 'delirium_beaten',
                           'Item total': 'item_total',
                           'HP up': 'hp_up',
                           'DMG up': 'dmg_up',
                           'Tears up': 'tears_up',
                           'Speed up': 'speed_up',
                           'Range up': 'range_up',
                           'Shot Speed up': 'shot_speed_up',
                           'Luck up': 'luck_up',
                           'Character': 'character'}, axis=1)

#gives full words to the shorthands in the loss column
full_words = db.sql("""--sql
SELECT
    * EXCLUDE(cause_of_loss),
    CASE
        WHEN cause_of_loss = 'r' THEN 'reset'
        WHEN cause_of_loss = 'o' THEN 'obstacle'
        WHEN cause_of_loss = 'n' THEN 'win'
        WHEN cause_of_loss = 'e' THEN 'enemy'
        WHEN cause_of_loss = 'b' THEN 'boss'
    END AS cause_of_loss
FROM snake_case_df
""").df()

#adding the other items column, can't split the line, won't run
full_words["other_items"] = full_words["item_total"] - full_words["hp_up"] - full_words["dmg_up"] - full_words["tears_up"] - full_words["speed_up"] - full_words["range_up"] - full_words["shot_speed_up"] - full_words["luck_up"]

#time intervals
full_words["time_td"] = pd.to_timedelta(full_words["time"])
full_words["time_lt_10"] = full_words["time_td"] < pd.to_timedelta(10, unit="m")
full_words["time_lt_20"] = full_words["time_td"] < pd.to_timedelta(20, unit="m")
full_words["time_lt_30"] = full_words["time_td"] < pd.to_timedelta(30, unit="m")
full_words["time_lt_40"] = full_words["time_td"] < pd.to_timedelta(40, unit="m")
full_words["time_gt_40"] = full_words["time_td"] > pd.to_timedelta(40, unit="m")
full_words["time_gt_30"] = full_words["time_td"] > pd.to_timedelta(30, unit="m")
full_words["time_gt_20"] = full_words["time_td"] > pd.to_timedelta(20, unit="m")
full_words["time_gt_10"] = full_words["time_td"] > pd.to_timedelta(10, unit="m")

full_words.to_csv("data/transformed_TBoI_stats.csv", sep=";")