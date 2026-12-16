from pages.loginpage import Loginpage
from utils import jsonreader
import pytest

from utils.config import Config

config = Config()
# login_invaliddata = []
invalidjsondata = jsonreader.read_json("invalid_credentiuals.json")
# for data in invalidjsondata:
#     login_invaliddata.append((data["Email_Address"],data["Password"]))


@pytest.mark.parametrize("email_address,password",[(config.PTA_Email_Address,config.PTA_Password)])
def test_login_with_valid_crdentials(page, email_address,password):
    loginpage = Loginpage(page)
    loginpage.launch_url()
    loginpage.enter_username(email_address)
    loginpage.enter_password(password)
    loginpage.validate_login()

@pytest.mark.parametrize("email_address,password",invalidjsondata)
def test_login_with_invalid_crdentials(page, email_address,password):
    loginpage = Loginpage(page)
    loginpage.launch_url()
    loginpage.enter_username(email_address)
    loginpage.enter_password(password)
    loginpage.validate_login()
    loginpage.check_error_message()



