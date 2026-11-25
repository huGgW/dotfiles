-- Prefix ctrl+b: pass it through to programs that use it themselves.
rex.bind("ctrl+b>ctrl+b", "pane.send_key", { key = "ctrl+b" })
rex.bind("ctrl+space", "pane.send_key", { key = "ctrl+`" })

rex.bind("ctrl+b>h", "pane.focus", { direction = "left" })
rex.bind("ctrl+b>j", "pane.focus", { direction = "down" })
rex.bind("ctrl+b>k", "pane.focus", { direction = "up" })
rex.bind("ctrl+b>l", "pane.focus", { direction = "right" })

rex.bind("ctrl+b>b", "client.sidebar.toggle")
rex.bind("ctrl+b>shift+n", "session.new")
rex.bind("ctrl+b>t", "session.switch")

rex.bind("ctrl+b>c", "client.tab.new")
rex.bind("ctrl+b>n", "client.tab.next")
rex.bind("ctrl+b>p", "client.tab.previous")
rex.bind("ctrl+b>b", "pane.move_to_new_tab")
rex.bind("ctrl+b>m", "pane.move_to_tab")

rex.bind("ctrl+b>r", "client.config.reload")
rex.bind("ctrl+b>shift+s", "client.settings")

rex.bind("ctrl+b>s", "pane.split", { direction = "down" })
rex.bind("ctrl+b>v", "pane.split", { direction = "right" })
