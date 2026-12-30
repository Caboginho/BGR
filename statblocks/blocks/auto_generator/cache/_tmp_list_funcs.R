
pkg <- "stats"
suppressPackageStartupMessages(library(pkg, character.only=TRUE))
env <- as.environment(paste0("package:", pkg))
objs <- ls(env)
for (obj in objs) {
  val <- get(obj, envir=env)
  if (is.function(val)) {
    fml <- tryCatch(formals(val), error=function(e) NULL)
    if (is.null(fml)) {
      args <- character(0)
    } else {
      args <- names(fml)
      if (is.null(args)) args <- character(0)
    }
    args <- args[args != "..."]
    cat(obj, paste(args, collapse=","), sep="|")
    cat("
")
  }
}
