import json
import math
import urllib.request

import pandas as pd

DPS_REPORT_URL = "https://dps.report"

def read_URL_list(urls):
    mechanics_df = get_empty_mechanic_df()
    players_df = get_empty_player_df()
    for url in urls:
        log_id = getUploadMetadata(url)["id"]
        data = getJson(log_id)
        mechanics_df=pd.concat([mechanics_df, get_mechanics_df(data, log_id)])
        players_df=pd.concat([players_df, get_players_df(data, log_id)])
    return mechanics_df, players_df

def getUploadMetadata(permalink):
    metadata_url = f"{DPS_REPORT_URL}/getUploadMetadata?permalink={permalink}"
    return request_helper(metadata_url)


def getJson(id):
    dps_url = f"{DPS_REPORT_URL}/getJson?id={id}"
    print(f"Grabbing DPS report from {dps_url}")
    return request_helper(dps_url)


def request_helper(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request) as url:
        data = json.load(url)
    return data

def get_empty_player_df():
    return pd.DataFrame(columns=["name", "profession", "log_id"])

def get_players_df(d, log_id):
    # instantiate df
    df = get_empty_player_df()
    # add ea. player to df
    for p in d["players"]:
        df.loc[p["account"]] = [p["name"], p["profession"], log_id]
    # df["log id"] = log_id
    return df

def get_empty_mechanic_df():
    return pd.DataFrame(columns=["mechanic_id","mechanic_name", "time", "actor", "log_id"])

def get_mechanics_df(d, log_id):
    # Make an initial dataframe indexed by position in df with columns for mechanic name, time, and actor
    df = get_empty_mechanic_df()
    # ensure we can store non-scalars in the mechanics columns
    for m in d['mechanics']:
        for md in m['mechanicsData']:
            df.loc[len(df)] = [m['name'], m['fullName'], md['time'], md['actor'], log_id]
    print(df)
    return df

def get_boon_df(d):
    df = pd.DataFrame(columns=["boon"])
    for p in d["players"]:
        for buff in p["buffUptimesActive"]:
            boon_id = buff["id"]
