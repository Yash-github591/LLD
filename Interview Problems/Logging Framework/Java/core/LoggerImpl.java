package core;

import appenders.ConsoleAppender;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/**
 * Main thread-safe implementation of the Logger interface.
 */
public class LoggerImpl implements Logger {
    private final String name;
    private LogLevel level;
    private final List<LogAppender> appenders;
    private final List<LogFilter> filters;

    public LoggerImpl() {
        this("DefaultLogger");
    }

    public LoggerImpl(String name) {
        this(name, true);
    }

    public LoggerImpl(String name, boolean addDefaultAppender) {
        this.name = name;
        this.level = LogLevel.DEBUG;
        this.appenders = Collections.synchronizedList(new ArrayList<>());
        this.filters = Collections.synchronizedList(new ArrayList<>());

        if (addDefaultAppender) {
            addAppender(new ConsoleAppender());
        }
    }

    public LoggerImpl(String name, LogConfiguration config) {
        this(name);
        this.level = config.getRootLevel();
    }

    @Override
    public synchronized void debug(String message) { log(LogLevel.DEBUG, message); }

    @Override
    public synchronized void info(String message) { log(LogLevel.INFO, message); }

    @Override
    public synchronized void warning(String message) { log(LogLevel.WARNING, message); }

    @Override
    public synchronized void error(String message) { log(LogLevel.ERROR, message); }

    @Override
    public synchronized void fatal(String message) { log(LogLevel.FATAL, message); }

    @Override
    public synchronized void log(LogLevel level, String message) {
        if (level == null || !level.isGreaterOrEqual(this.level)) {
            return;
        }

        LogMessage logMessage = new LogMessage.Builder()
            .level(level)
            .message(message)
            .source(getCallingClass())
            .build();

        // Chain of Responsibility: early termination if any filter rejects
        synchronized (filters) {
            for (LogFilter filter : filters) {
                if (!filter.shouldLog(logMessage)) {
                    return;
                }
            }
        }

        // Strategy: send to all enabled appenders
        synchronized (appenders) {
            for (LogAppender appender : appenders) {
                if (appender.isEnabled(level)) {
                    appender.append(logMessage);
                }
            }
        }
    }

    @Override
    public void setLevel(LogLevel level) {
        this.level = level != null ? level : LogLevel.ERROR;
    }

    @Override
    public void addAppender(LogAppender appender) {
        if (appender != null) appenders.add(appender);
    }

    @Override
    public void addFilter(LogFilter filter) {
        if (filter != null) filters.add(filter);
    }

    @Override
    public void removeFilter(LogFilter filter) {
        filters.remove(filter);
    }

    public String getName() { return name; }
    public LogLevel getLevel() { return level; }

    @Override
    public List<LogAppender> getAppenders() {
        return new ArrayList<>(appenders);
    }

    @Override
    public List<LogFilter> getFilters() {
        return new ArrayList<>(filters);
    }

    private String getCallingClass() {
        StackTraceElement[] stack = Thread.currentThread().getStackTrace();
        for (StackTraceElement element : stack) {
            String className = element.getClassName();
            if (!className.equals(Thread.class.getName()) && !className.equals(LoggerImpl.class.getName())) {
                return className;
            }
        }
        return name;
    }
}
