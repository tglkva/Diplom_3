from selenium.webdriver.common.by import By



class ConstructorPageLocators:

    CONSTRUCTOR_PAGE_URL ="https://stellarburgers.education-services.ru"
    CONSTRUCTOR_BUTTON = (By.XPATH, "(//p[text()='Конструктор'])")
    COLLECT_BURGER_TEXT = (By.XPATH, "(//h1[text()='Соберите бургер'])")
    BUN_R2_D3_IMG = (By.XPATH, "(//img[@alt='Флюоресцентная булка R2-D3'])")
    INGREDIENT_DETAILS_TEXT = (By.XPATH,"(//h2[text()='Детали ингредиента'])")
    INGREDIENT_DETAILS_CLOSE_BUTTON =(By.XPATH, "(//*[@id='root']/div/section[1]/div[1]/button)")
    MOVE_HERE = (By.XPATH, "(//span[text()='Перетяните булочку сюда (верх)'])")
    BUN_R2_D3_IMG_COUNTER = (By.XPATH, "(//*[@id='root']/div/main/section[1]/div[2]/ul[1]/a[1]/div[1])")