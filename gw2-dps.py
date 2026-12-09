import argparse

import dps_report as dr

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('url', help='dps.report url')
    args = parser.parse_args()

    mech_df, player_df = dr.read_URL_list([args.url])


    mechanics_list = mech_df['mechanic_name'].unique()
    print("\nList of mechanics:")
    print(mechanics_list)

    print("\nWho died when?")
    death_df = mech_df.loc[mech_df['mechanic_id'] == 'Dead'].sort_values('time')
    print(death_df)

    print("\nWhat about exposures?")
    exposed_df = mech_df.loc[mech_df['mechanic_id'] == 'Exposed'].sort_values('time')
    print(exposed_df)
