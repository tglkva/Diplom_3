from selenium.webdriver.common.by import By


class OrderFeedPageLocators:

    ORDER_FEED_PAGE = "https://stellarburgers.education-services.ru/feed"
    ORDER_FEED_BUTTON = (By.XPATH, "(//p[text()='Лента Заказов'])")
    ORDER_FEED_TEXT = (By.XPATH, "(//h1[text()='Лента заказов'])")
    IN_WORK_ZONE = (By.XPATH, "(//ul[@class='OrderFeed_orderList_cBvyi'])")
    ORDER_LIST_IN_WORK = (By.XPATH, "( //ul[@class='OrderFeed_orderList_cBvyi'])")
    COMPLETED_FOR_ALL_TIME_NUMBER = (By.XPATH, "(//p[text()='Выполнено за все время:']/following-sibling::p)")
    COMPLETED_FOR_TODAY_NUMBER = (By.XPATH, "(//p[text()='Выполнено за сегодня:']/following-sibling::p)")
    CONSTRUCTOR_BUTTON = (By.XPATH, "(//p[text()='Конструктор'])")
    LIST_IN_WORK = (By.XPATH,"(//ul[@class='OrderFeed_orderList_cBvyi']//div[contains(text(), '{order_number}')]")
    ORDER_NUMBER = (By.XPATH, "(//div[contains(text(), '{order_number}')])")