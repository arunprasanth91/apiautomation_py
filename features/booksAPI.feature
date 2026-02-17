# Created by ARUNP at 17-02-2026
Feature: Verify if Books are added and deleted using library API
  # Enter feature description here

Background:
  Given Update the AddBook payload to have different ISBN and AISLE number evertime I add a book

  @smoke
  Scenario: Verify AddBook API functionality
    Given the book details which needs to be added to Library
    When we execute the AddBook POSTAPI method
    Then book is successfully added




