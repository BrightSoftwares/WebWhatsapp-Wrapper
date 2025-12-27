import unittest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from configparser import ConfigParser
import csv, os, random
import config


def get_chromewebdriver():
    wblocation = "/app/python-automation/chromedriver" #.format(os.path.dirname(os.path.realpath(__file__)))
    print("Instanciate a web driver from location", wblocation)
    #return webdriver.Chrome(wblocation)
    return webdriver.Firefox()


def login(driver, username, password):
    print("Login in with credentials")

    print("implicitly_wait > Wait for 20 seconds")
    driver.implicitly_wait(20)

    url = "https://pua.azdes.gov/vosnet/loginintro.aspx?login=e&action=&plang=E&qlink=1"
    print("Navigating to login page", url)
    driver.get(url)

    print("Wait for the username field to be available")
    myElem = WebDriverWait(driver, 3).until(EC.presence_of_element_located((By.XPATH, '//*[@id="txtUserName"]')))

    print("Done. Enter the login and password and clicke the button")
    driver.implicitly_wait(20)
    driver.find_element_by_xpath('//*[@id="txtPassword"]').click()
    driver.find_element_by_xpath('//*[@id="txtPassword"]').send_keys(password)
    driver.find_element_by_xpath('//*[@id="txtUserName"]').send_keys(username)
    driver.find_element_by_xpath('//*[@id="ctl00_Main_content_cmdLoginButt"]').click()


def detect_available_messages_dialogbox(driver):

    print("Checking if there is a dialog box showing available messages.")
    driver.implicitly_wait(20)
    delay = 3
    try:
        myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, '//*[@id="ctl00_Main_content_ucDashboard_ctl00_widget4"]/div[2]/div/table/tbody/tr/td[1]/a')))

        print("Found. Clicking on the close button")
        driver.find_element_by_xpath('//*[@id="ctl00_bodyid"]/div[19]/div[3]/div/button').click()
    except TimeoutException:
            print("No dialog box found after 3 seconds search")


def navigate_to_beneficialplans_page(driver):
    delay = 3
    xpath = '//*[@id="ctl00_Main_content_ucDashboard_ctl00_widget4"]/div[2]/div/table/tbody/tr/td[1]/a'
    myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))

    print("Found. Clicking on the navigation link")
    driver.find_element_by_xpath(xpath).click()

def start_benefit_certification(driver):
    delay = 3
    xpath = '//*[@id="ctl00_Main_content_ucBenefitClaimInformation_ucWeeklyCertificationsReview1_cmdFileWeeklyCertification"]'
    myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))

    print("Found. Clicking on the navigation link")
    driver.find_element_by_xpath(xpath).click()


def weeklycertification_step1(driver):

    delay = 3
    elt_id = 'ctl00_Main_content_butNextWeeklyCertificationProcess'
    myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.ID, elt_id)))

    print("Found. Clicking on the next button")
    driver.find_element_by_id(elt_id).click()


def weeklycertification_step2_obeythelaw(driver):
    # waitforelement_and_click_byid(driver, "ctl00_Main_content_Label1")
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_Label1"]')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextUnemploymentCompensationFraud"]')


def weeklycertification_step3_contactinfo(driver):
    waitforelement_and_click_byid(driver, "ctl00_Main_content_btnNextContactInformation")


def weeklycertification_step4_majordisasterinfo(driver):
    choices = [
        '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPandemicUnempReason"]/tbody/tr[2]/td/label',
        '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPandemicUnempReason"]/tbody/tr[3]/td/label',
        '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPandemicUnempReason"]/tbody/tr[6]/td/label'
    ]
    choosen_xpath = random.choice(choices)
    waitforelement_and_click_byxpath(driver, choosen_xpath)

    # Click the yes i understand box
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPandemicUnempAck"]/tbody/tr/td/label')

    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step5_abilityavailability(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbAvailability"]/tbody/tr/td[1]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')



def weeklycertification_step6_workercompensation(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbWorkersComp"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step7_privateincomeprotectoin(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPrivateIncomeProtection"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step8_supplementalunemployment(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbSupplementalUnemploymentBenefit"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step9_pensionallowance(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbPension"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step10_training(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbTraining"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step11_training(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_ucEligibilityQuestions_rbDUAStillUnemployed"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextWeeklyCertificationQuestions"]')


def weeklycertification_step12_refused(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_rbJobOffersRefused"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextJobOffersRefusedStep1"]')


def weeklycertification_step13_workactivity(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_rbEarningsWorkActivity"]/tbody/tr/td[2]/label')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnNextEarningsWorkStep1"]')


def weeklycertification_step14_unemploymentended(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ffResponse13554"]')
    driver.find_element_by_xpath('//*[@id="ffResponse13554"]').send_keys("Unumployment issues")
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnFFNext"]')


def weeklycertification_step15_summaryearnedmoney(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_lblCertified"]')
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnFinishSummary"]')


def weeklycertification_step16_expectnext(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ctl00_Main_content_btnContinueInSeriesYes"]')


def weeklycertification_step17_exitweeklycertification(driver):
    waitforelement_and_click_byxpath(driver, '//*[@id="ff_ReturnTo"]')
    waitforelement_and_click_byxpath(driver, '//*[@id="btn-dialog-save"]')


def waitforelement_and_click_byid(driver, id):

    delay = 13
    # elt_id = 'ctl00_Main_content_butNextWeeklyCertificationProcess'
    myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.ID, id)))

    print("Found. Clicking on the next button")
    driver.find_element_by_id(id).click()


def waitforelement_and_click_byxpath(driver, xpath):
    delay = 13
    # xpath = '//*[@id="ctl00_Main_content_ucBenefitClaimInformation_ucWeeklyCertificationsReview1_cmdFileWeeklyCertification"]'
    myElem = WebDriverWait(driver, delay).until(EC.presence_of_element_located((By.XPATH, xpath)))

    print("Found. Clicking on the navigation link")
    driver.find_element_by_xpath(xpath).click()
