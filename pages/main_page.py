import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    # Прием куки
    @allure.step('Прием Куки')
    def accept_cookie(self):
        return self.click_to_element(MainPageLocators.button_cookie)

    # Клик по кнопке Заказать вверху страницы
    @allure.step('Клик по кнопке Заказать вверху страницы')
    def click_for_order_button_up(self):
        return self.click_to_element(MainPageLocators.order_button_up)

    # Скролл страницы вниз до кнопки Заказать
    @allure.step('Скролл страницы вниз до кнопки Заказать')
    def scroll_for_order_button_down(self):
        button_order_finish = self.find_element_with_wait(MainPageLocators.order_button_down)
        self.scroll_for_element(button_order_finish)

    # Клик по кнопке Заказать внизу страницы
    @allure.step('Клик по кнопке Заказать внизу страницы')
    def click_for_order_button_down(self):
        return self.click_to_element(MainPageLocators.order_button_down)

    # Создание заказа
    def created_order(self, button):
        self.click_to_element(button)

    @allure.step('Скролл страницы до последнего вопроса')
    def scroll_for_question_block(self):
        last_question = self.find_element_with_wait(MainPageLocators.question_locator_for_scroll)
        return self.scroll_for_element(last_question)

    # Клик по стрелочке Вопроса
    @allure.step('Клик на Вопрос')
    def click_for_question (self, question_id):
        locator_question = self.format_locators(MainPageLocators.question_locator, question_id)
        self.scroll_for_question_block()
        self.click_to_element(locator_question)

    @allure.step('Получение ответа на Вопрос')
    # Получение ответа на Вопрос
    def get_answer_text(self, question_id):
        locator_answer = self.format_locators(MainPageLocators.answer_locator, question_id)
        self.scroll_for_question_block()
        return self.get_text_from_element(locator_answer)

    @allure.step('Проверяем ответ на Вопрос')
    # Проверка ответа на Вопрос
    def check_answer_for_question(self, question_id):
        self.click_for_question(question_id)
        return self.get_answer_text(question_id)