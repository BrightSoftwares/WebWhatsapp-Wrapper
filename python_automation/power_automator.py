import unittest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from configparser import ConfigParser
import csv
import config
import automation_utils as utils


class PuaAutomation(unittest.TestCase):
    # def read_config(self):
    #     self.username = config.username
    #     self.password = config.password
    
    def setUp(self):
        # self.read_config()
        self.driver = utils.get_chromewebdriver()

    
    def post_a_pua(self, username, password):
        # self.login_pua_site()
        utils.login(self.driver, username, password)

        utils.detect_available_messages_dialogbox(self.driver)

        utils.navigate_to_beneficialplans_page(self.driver)

        utils.start_benefit_certification(self.driver)

        utils.weeklycertification_step1(self.driver)

        utils.weeklycertification_step2_obeythelaw(self.driver)

        utils.weeklycertification_step3_contactinfo(self.driver)

        utils.weeklycertification_step4_majordisasterinfo(self.driver)

        utils.weeklycertification_step5_abilityavailability(self.driver)

        utils.weeklycertification_step6_workercompensation(self.driver)

        utils.weeklycertification_step7_privateincomeprotectoin(self.driver)

        utils.weeklycertification_step8_supplementalunemployment(self.driver)

        utils.weeklycertification_step9_pensionallowance(self.driver)

        utils.weeklycertification_step10_training(self.driver)

        utils.weeklycertification_step11_training(self.driver)

        utils.weeklycertification_step12_refused(self.driver)

        utils.weeklycertification_step13_workactivity(self.driver)

        utils.weeklycertification_step14_unemploymentended(self.driver)

        utils.weeklycertification_step15_summaryearnedmoney(self.driver)

        utils.weeklycertification_step16_expectnext(self.driver)

        utils.weeklycertification_step17_exitweeklycertification(self.driver)

        # utils.weeklycertification_step18(self.driver)


    def test_process_users(self):
        with open('database.csv') as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            next(csv_reader)
            line_count = 0
            for row in csv_reader:
                username = row[0]
                password = row[1]

                print("Processing username ", username)
                self.post_a_pua(username, password)
                
            print(f'Processed {line_count} lines.')



    def tearDown(self):
        # notify()
        #   Displays what # of requests changed from and to
        #print(str(count) + " -> " + str(count2))
        #   Displays # of times bot page has been shown.
        #print("Test fail rate: " + str(number_fail) + "/" + str(iteration) )
        try:
        #   Shut down the driver if it's still up for some reason
            self.driver.close()
            pass
        except:
            return

if __name__ == "__main__":
        
    unittest.main()