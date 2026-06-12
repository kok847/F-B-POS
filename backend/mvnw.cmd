@echo off
setlocal
set MVNW_DIR=%~dp0.mvn\wrapper
set MVNW_JAR=%MVNW_DIR%\maven-wrapper.jar
if not exist "%MVNW_JAR%" (
  echo maven-wrapper.jar not found, attempting to download...
  if exist "%ProgramFiles%\Git\usr\bin\curl.exe" (
    "%ProgramFiles%\Git\usr\bin\curl.exe" -sSfLo "%MVNW_JAR%" "https://repo1.maven.org/maven2/io/takari/maven-wrapper/0.5.6/maven-wrapper-0.5.6.jar"
  ) else (
    powershell -Command "(New-Object System.Net.WebClient).DownloadFile('https://repo1.maven.org/maven2/io/takari/maven-wrapper/0.5.6/maven-wrapper-0.5.6.jar','%MVNW_JAR%')"
  )
)

java -jar "%MVNW_JAR%" %*
