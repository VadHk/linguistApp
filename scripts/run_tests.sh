#!/bin/bash
# This script runs the unit tests for the project.
python -m unittest discover -s tests -p "*.py"
# python -m unittest tests.user_test 
# python -m unittest tests.deck_test 
# python -m unittest tests.card_test
read -p "Press any key to continue..."