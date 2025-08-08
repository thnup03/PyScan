from utils.logger import setup_logger
import pandas as pd

logger=setup_logger()

def analyze_log_txt(file):
    total_lines=0
    error_count=0
    warning_count=0
    info_count=0

   
    if hasattr(file,"read"):
        lines=file.read().decode("utf-8").splitlines()
    else:
        with open(file,'r') as f:
            lines=f.readlines()

    for line in lines:
        total_lines+=1

        if "ERROR" in line:
            error_count+=1
        elif "WARNING" in line:
            warning_count+=1
        elif "INFO" in line:
            info_count+=1

    results={
        "total_lines":total_lines,
        "error_count":error_count,
        "warning_count":warning_count,
        "info_count":info_count
    }

    logger.info(f"File Analyzed : {getattr(file,'name',file)}")
    logger.info(f"Total lines : {total_lines}")
    logger.info(f"Total errors : {error_count}")
    logger.info(f"Total warning : {warning_count}")
    logger.info(f"Total info : {info_count}")

    return results