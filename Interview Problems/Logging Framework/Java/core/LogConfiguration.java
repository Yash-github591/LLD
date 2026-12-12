package core;

/**
 * Holds configuration settings for a Logger instance.
 */
public class LogConfiguration {
    private LogLevel rootLevel;

    public LogConfiguration() {
        this.rootLevel = LogLevel.DEBUG;
    }

    public LogConfiguration(LogLevel rootLevel) {
        this.rootLevel = rootLevel != null ? rootLevel : LogLevel.ERROR;
    }

    public LogLevel getRootLevel() {
        return rootLevel;
    }

    public void setRootLevel(LogLevel rootLevel) {
        this.rootLevel = rootLevel != null ? rootLevel : LogLevel.ERROR;
    }

    @Override
    public String toString() {
        return "LogConfiguration{rootLevel=" + rootLevel + "}";
    }
}
