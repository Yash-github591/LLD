package core;

/**
 * Strategy interface for formatting LogMessage objects into strings.
 */
public interface LogFormatter {
    String format(LogMessage message);
    void setPattern(String pattern);
    String getPattern();
    void setDateFormat(String dateFormat);
}
