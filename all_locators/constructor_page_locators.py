from selenium.webdriver.common.by import By



class ConstructorPageLocators:

    CONSTRUCTOR_PAGE_URL ="https://stellarburgers.education-services.ru"
    CONSTRUCTOR_BUTTON = (By.XPATH, "(//p[text()='Конструктор'])")
    COLLECT_BURGER_TEXT = (By.XPATH, "(//h1[text()='Соберите бургер'])")
    BUN_R2_D3_IMG = (By.XPATH, "(//img[@alt='Флюоресцентная булка R2-D3'])")
    INGREDIENT_DETAILS_TEXT = (By.XPATH,"(//h2[text()='Детали ингредиента'])")
    INGREDIENT_DETAILS_CLOSE_BUTTON =(By.XPATH, "(//button[contains(@class, 'close')])[1]")
    MOVE_HERE = (By.XPATH, "(//span[text()='Перетяните булочку сюда (верх)'])")
    BUN_R2_D3_IMG_COUNTER = (By.XPATH, "(//p[contains(@class, 'counter_counter')])[1]")