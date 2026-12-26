if vim.g.neovide then
    vim.o.guifont = "Jetendard:h13"

    vim.g.neovide_opacity = 0.8
    vim.g.neovide_normal_opacity = 0.8

    vim.g.neovide_window_blurred = true


    -- macOS는 Command(<D-...>), 그 외는 Ctrl(<C-...>)로 키 접두사 설정
    local mod = vim.fn.has("macunix") == 1 and "D" or "C"

    -- 복사 (비주얼 모드)
    vim.keymap.set("v", "<" .. mod .. "-c>", '"+y', { silent = true, desc = "Copy" })

    -- 붙여넣기 (노멀, 인서트, 비주얼, 커맨드, 터미널 모드)
    local paste = function()
        vim.api.nvim_paste(vim.fn.getreg("+"), true, -1)
    end
    vim.keymap.set({ "n", "i", "v", "c", "t" }, "<" .. mod .. "-v>", paste, { silent = true, desc = "Paste" })
end
