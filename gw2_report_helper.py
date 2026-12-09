import json
import urllib.request

import pandas as pd

DPS_REPORT_URL = "https://dps.report"
WINGMAN_URL = "https://gw2wingman.nevermindcreations.de"

def read_URL_list(urls):
    mechanics_df = get_empty_mechanic_df()
    players_df = get_empty_player_df()
    for url in urls:
        data = request_helper(get_request_rul(url))
        mechanics_df=pd.concat([mechanics_df, get_mechanics_df(data, url)])
        players_df=pd.concat([players_df, get_players_df(data, url)])
    return mechanics_df, players_df

def get_request_rul(url):
    if DPS_REPORT_URL in url:
        return f"{DPS_REPORT_URL}/getJson?permalink={url}"
    elif WINGMAN_URL in url:
        return f"{WINGMAN_URL}/api/getFullJson/{url.split('/')[-1]}"
    else:
        return None

def request_helper(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(request) as url:
        data = json.load(url)
    return data

def get_empty_player_df():
    return pd.DataFrame(columns=["name", "profession", "source"])

def get_players_df(d, log_id):
    # instantiate df
    df = get_empty_player_df()
    # add ea. player to df
    for p in d["players"]:
        df.loc[p["account"]] = [p["name"], p["profession"], log_id]
    # df["log id"] = log_id
    return df

def get_empty_mechanic_df():
    return pd.DataFrame(columns=["mechanic_id","mechanic_name", "time", "actor", "source"])

def get_mechanics_df(d, log_id):
    # Make an initial dataframe indexed by position in df with columns for mechanic name, time, and actor
    df = get_empty_mechanic_df()
    # ensure we can store non-scalars in the mechanics columns
    for m in d['mechanics']:
        for md in m['mechanicsData']:
            df.loc[len(df)] = [m['id'], m['fullName'], md['time'], md['actor'], log_id]
    return df

def get_boon_df(d):
    df = pd.DataFrame(columns=["boon"])
    for p in d["players"]:
        for buff in p["buffUptimesActive"]:
            boon_id = buff["id"]
