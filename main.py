from utils.logger import setup_logger
from analyzer.file_reader import get_file
from analyzer.csv_analyzer import analyze_csv
from analyzer.log_parser import analyze_log_txt
logger=setup_logger()

def main(directory='sample_data'):
    logger.info(f"scanning directory {directory}")
    files=get_file(directory)
    
    logger.info(f"Total files found = {len(files)}")
    for file in files:
        logger.info(f"{file}")
        if file.endswith('.csv'):
            analyze_csv(file)
        
        elif file.endswith('.log') or file.endswith('.txt'):
            analyze_log_txt(file)
        
        else:
            logger.info(f"Unsupported file type")

if __name__=='__main__':
    main()