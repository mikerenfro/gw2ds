import sys
import gw2_report_helper

if __name__ == "__main__":

    # print(sys.argv[1:])
    mech_df, player_df = gw2_report_helper.read_URL_list(sys.argv[1:])


    mechanics_list = mech_df['mechanic_name'].unique()
    print("\nList of mechanics:")
    print(mechanics_list)

    print("\nWho died when?")
    death_df = mech_df.loc[mech_df['mechanic_name'] == 'Dead'].sort_values('time').drop("source", axis=1)
    print(death_df)

    print("\nWhat about Pool of Despair Hit?")
    exposed_df = mech_df.loc[mech_df['mechanic_name'] == 'Pool of Despair Hit'].sort_values('time').drop("source", axis=1)
    print(exposed_df)
    print("\n Lets count hits per player")
    print(exposed_df["actor"].value_counts())

