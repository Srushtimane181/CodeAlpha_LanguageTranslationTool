
import argostranslate.package

print("Checking available translation languages...")

argostranslate.package.update_package_index()

packages = argostranslate.package.get_available_packages()

print("\nAvailable English translations:\n")

for package in packages:
    if package.from_code == "en":
        print(package.from_code, "to", package.to_code)

print("\nTotal packages:", len(packages))
