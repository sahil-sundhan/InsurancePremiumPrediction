from settings import *

def extract():
    try:
        data = DB.read_table(CONFIG['database']['table'])
        build_data = data.loc[:CONFIG['raw_data_size']['build_size']-1, :].reset_index(drop=True)
        live_data = data.loc[CONFIG['raw_data_size']['build_size']:, :].reset_index(drop=True)
        FILE.save_csv(build_data, CONFIG['files']['build_data'], index=False)
        FILE.save_csv(live_data, CONFIG['files']['live_data'], index=False)
    except Exception as E:
        print(f"Error occured while extracting data: {E}")

if __name__ == '__main__':
    extract()