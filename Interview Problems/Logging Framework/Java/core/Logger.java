package core;

import java.util.List;

/**
 * Main interface for logging operations.
 * Provides methods for logging at different levels and managing appenders and filters.
 */
public interface Logger {
    void debug(String message);
    void info(String message);
    void warning(String message);
    void error(String message);
    void fatal(String message);

    void log(LogLevel level, String message);

    void setLevel(LogLevel level);
    void addAppender(LogAppender appender);
    void addFilter(LogFilter filter);
    void removeFilter(LogFilter filter);

    List<LogAppender> getAppenders();
    List<LogFilter> getFilters();
}
