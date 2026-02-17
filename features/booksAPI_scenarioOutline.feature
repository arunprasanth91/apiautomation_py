# Created by ARUNP at 17-02-2026
Feature: Verify if Books are added and deleted using library API
  # Enter feature description here

  @regression
  Scenario Outline: Verify AddBook API functionality
    Given I have the addBook payload with <isbn> and <aisle> details
    Given the book details which needs to be added to Library
    When we execute the AddBook POSTAPI method
    Then book is successfully added

    Examples:
    |isbn|aisle|
    |1702264|1702264|
    |1702268|1702268|
    |1702269|1702269|




