import logging
import module1
import module2

# 创建全局日志记录器
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG,\
        format='%(asctime)s-%(name)s - %(levelname)s - %(message)s',\
        filename='test_app.log',\
        filemode='a')


'''
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler('my_test.log')
formatter = logging.Formatter('%(asctime)s - %(name)s \
        -%(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)
'''
def main():
    logger.info('This is a Message From Main')

    module1.test_log()
    module2.test_log()

if __name__ == '__main__':
    main()
